"""
Runs MindPatch's AI on 14 simulated days for each persona, twice:
once with learning switched off and once with it on, using exactly the same simulated days.

Everything here is SIMULATED. The point is to check the logic: do the rules fire when they should,
do the guardrails hold, and does the learning move things in a sensible direction?
It cannot show that MindPatch would help real students. That needs real testing (Stage 5 and beyond).

Usage: python simulate.py            -> writes results/*.json and prints a summary
"""
import json, os, random, statistics, copy
from datetime import date, timedelta
import mindpatch_ai as ai

HERE = os.path.dirname(os.path.abspath(__file__))
P = json.load(open(os.path.join(HERE, "personas.json"), encoding="utf-8"))
OUT = os.path.join(HERE, "results")
os.makedirs(OUT, exist_ok=True)
SEED = 7


def clamp(x, lo, hi):
    return max(lo, min(hi, x))

def hhmm(t):
    t = int(round(t)) % 1440
    return f"{t // 60:02d}:{t % 60:02d}"


def make_days(p, start, n, seed):
    """The 'world': what happens to the persona each day, fixed before the app does anything."""
    r = random.Random(seed)
    days = []
    for i in range(n):
        d = start + timedelta(days=i)
        wkend = d.weekday() >= 5
        mu, sd = p["data"]["screen_weekend" if wkend else "screen_weekday"]
        screen = int(clamp(r.gauss(mu, sd), 60, 900))
        social = int(screen * clamp(r.gauss(p["data"]["social_share"], 0.05), 0.05, 0.9))
        n40 = max(0, int(round(r.gauss(p["data"]["sessions40"], 1.0))))
        sessions = [r.randint(40, 75) for _ in range(n40)] + [r.randint(5, 35) for _ in range(6)]
        n50 = sum(1 for _ in range(3) if r.random() < p["data"]["long50_per_day"] / 3)
        long50_times = sorted(r.randint(16 * 60, 21 * 60 + 30) for _ in range(n50))
        pick = int(clamp(r.gauss(*p["data"]["pickups"]), 10, 300))
        late = int(clamp(r.gauss(*p["data"]["late_night"]), 0, 300))
        ck = p["checkin"]["weekend" if wkend else "weekday"]
        natural = ai.mins(ck[0]) + r.gauss(0, ck[1])
        dl = None
        for x in p["deadlines"]:
            left = x["due_day"] - (i + 1)
            if 0 <= left <= 7:
                due = start + timedelta(days=x["due_day"] - 1)
                dl = {"name": x["name"], "days": left, "due": "tomorrow" if left == 1 else ("today" if left == 0 else due.strftime("%A"))}
                break
        n_pause = sum(1 for _ in range(4) if r.random() < p["data"]["pause_events"] / 4)
        days.append({"date": d, "screen_min": screen, "social_min": social, "sessions": sessions, "pickups": pick,
                     "late_night_min": late, "natural_checkin": natural, "deadline": dl, "long50_times": long50_times,
                     "noise": r.gauss(0, p["mood"]["sd"]), "u": [r.random() for _ in range(40)], "n_pause": n_pause,
                     "pause_times": sorted(r.choice([r.randint(18 * 60, 21 * 60), r.randint(23 * 60, 24 * 60 + 30)]) for _ in range(n_pause))})
    return days


def run(key, learning, overrides=None, seed=SEED, days=None):
    p = P["personas"][key]
    prof = p["profile"]
    ai.LEARNING_ENABLED = learning
    start = date.fromisoformat(P["start_date"])
    world = make_days(p, start, days or P["days"], seed * 1000 + sum(map(ord, key)))
    for i, o in (overrides or {}).items():
        world[i].update({k: v for k, v in o.items() if k in ("long50_times", "natural_checkin", "screen_min", "social_min", "sessions", "pickups", "deadline")})
    history, log = [], []
    broke_yesterday = False
    for i, w in enumerate(world):
        u = iter(w["u"])
        today = w["date"]
        rec = {k: w[k] for k in ("date", "screen_min", "social_min", "sessions", "pickups", "late_night_min", "deadline")}
        rec["offers"], rec["pushes"] = [], []
        state = ai.learn(history, today)

        # mood for today (yesterday's break helps a bit; a close deadline hurts a bit)
        m = p["mood"]["base"] + w["noise"] + (p["mood"]["break_effect"] if broke_yesterday else 0)
        if w["deadline"] and w["deadline"]["days"] <= 2:
            m -= p["mood"]["deadline_stress"]
        mood = int(clamp(round(m), 1, 5))

        # R3 live nudges during the day
        sent = 0
        for t in w["long50_times"]:
            ok, why = ai.live_nudge("R3", t, prof, today, sent, None, history)
            rec["pushes"].append({"rule": "R3", "time": hhmm(t), "sent": ok, "why": why})
            if ok:
                sent += 1
                out = "completed" if next(u) < p["respond"]["R3"] else "ignored"
                rec["offers"].append({"key": "R3", "outcome": out})

        # C1 evening check-in
        nudge = ai.checkin_time(prof, today.weekday(), state)
        ok, why = ai.live_nudge("C1", nudge, prof, today, sent, None, history)
        rec["pushes"].append({"rule": "C1", "time": hhmm(nudge), "sent": ok, "why": why})
        natural = w["natural_checkin"]
        close = ok and abs(natural - nudge) <= 20
        checked = next(u) < (p["checkin"]["p_close"] if close else p["checkin"]["p_far"])
        if ok:
            sent += 1
            rec["offers"].append({"key": "C1", "outcome": "completed" if checked else "ignored"})
        rec["nudge_time"] = hhmm(nudge)
        rec["_natural"] = natural
        rec["checkin_time"] = hhmm(max(natural, nudge + 2)) if checked else None
        rec["mood"] = mood if checked else None
        if overrides and i in overrides:
            rec.update({k: v for k, v in overrides[i].items() if k not in ("long50_times", "natural_checkin")})
            mood = rec["mood"]; checked = True

        rec["break_done"] = False
        rec["any_done"] = any(o["key"] == "R3" and o["outcome"] == "completed" for o in rec["offers"])
        plan = None
        if checked:
            day = dict(rec, mood=mood)
            plan = ai.build_plan(day, prof, history)
            for it in plan["items"]:
                if it["kind"] == "break":
                    if it.get("new_idea"):
                        rec["offers"].append({"key": "new_idea:" + it["new_idea"], "outcome": "shown"})
                    appeal = statistics.mean(p["likes"][a] for a in it["activities"])
                    started = next(u) < p["respond"]["break_base"] * appeal
                    rec["offers"].append({"key": "break", "outcome": "completed" if started else "declined"})
                    if started:
                        rec["break_done"] = rec["any_done"] = True
                        for a in it["activities"] + ([it["new_idea"]] if it.get("new_idea") else []):
                            rec["offers"].append({"key": a, "where": "break", "slot": "new" if a == it.get("new_idea") else "main",
                                                  "outcome": "completed" if next(u) < p["likes"][a] else "shown"})
                elif it["kind"] in ("focus", "winddown"):
                    ok2 = next(u) < p["respond"][it["kind"]]
                    rec["offers"].append({"key": it["kind"], "outcome": "completed" if ok2 else "declined"})
                    rec["any_done"] |= ok2

        # pause cards (opening a chosen app in a study block or late at night)
        last_pause, swaps, shown_cards = None, 0, 0
        opts = ai.pause_card_options(ai.learn(history, today))
        for t in w["pause_times"]:
            ok, why = ai.live_nudge("pause", t, prof, today, 0, last_pause, history, app=prof["pause_apps"][0])
            if not ok:
                continue
            shown_cards += 1
            last_pause = t
            picked = next((a for a in opts if next(u) < p["likes"][a] * p["respond"]["pause_k"]), None)
            for a in opts:
                rec["offers"].append({"key": a, "where": "pause", "outcome": "completed" if a == picked else "shown"})
            if picked:
                swaps += 1
        rec["pause"] = {"shown": shown_cards, "swapped": swaps, "options": opts}
        rec["plan"] = plan
        broke_yesterday = rec["break_done"]
        history.append(rec)
        log.append(rec)
    return log


def rate(log, key, lo, hi):
    o = [x for d in log[lo:hi] for x in d["offers"] if x["key"] == key]
    return (sum(x["outcome"] == "completed" for x in o) / len(o)) if o else None, len(o)


def activity_hit(log, lo, hi):
    """Of the break ideas shown on the break screen, how many did the user actually do?"""
    o = [x for d in log[lo:hi] for x in d["offers"] if x["key"] in ai.ACT and d["break_done"]
         and x["key"] in next((it["activities"] for it in (d["plan"] or {}).get("items", []) if it["kind"] == "break"), [])]
    return (sum(x["outcome"] == "completed" for x in o), len(o))


def nudge_gap(log, lo, hi):
    """Minutes between the check-in notification and when the user really tends to check in."""
    return [abs(ai.night(ai.mins(d["nudge_time"])) - ai.night(d["_natural"])) for d in log[lo:hi]]


def summary(log):
    s = {}
    for name, lo, hi in (("days_1_5", 0, 5), ("days_6_14", 5, 14)):
        br, nb = rate(log, "break", lo, hi)
        ck = sum(1 for d in log[lo:hi] if d["mood"] is not None)
        ps = sum(d["pause"]["shown"] for d in log[lo:hi]); sw = sum(d["pause"]["swapped"] for d in log[lo:hi])
        s[name] = {"checkins": f"{ck}/{hi - lo}", "checkin_rate": round(ck / (hi - lo), 2),
                   "break_start_rate": None if br is None else round(br, 2), "breaks_offered": nb,
                   "pause_swap_rate": round(sw / ps, 2) if ps else None, "pause_cards": ps}
    return s


def jsonable(o):
    if isinstance(o, date):
        return o.isoformat()
    raise TypeError


# Day 14 for Aanya is the exact day shown in the prototype (Monday 7 December).
AANYA_DAY14 = {13: {"mood": 2, "tags": ["Stressed", "Tired"], "screen_min": 380, "social_min": 125,
                    "sessions": [50, 44, 41, 25, 18, 12], "pickups": 96, "checkin_time": "21:41",
                    "long50_times": [21 * 60 + 16], "natural_checkin": 21 * 60 + 41,
                    "deadline": {"name": "IA", "days": 4, "due": "Friday"}}}

def run_metrics(log, lo=5, hi=14):
    m = {}
    m["checkins"] = sum(d["mood"] is not None for d in log[lo:hi])
    r1 = [d for d in log[lo:hi] if d["plan"] and any(it["rule"] == "R1" for it in d["plan"]["items"])]
    m["r1_offered"], m["r1_started"] = len(r1), sum(d["break_done"] for d in r1)
    o = [x for d in log[lo:hi] for x in d["offers"] if x["key"] == "break"]
    m["break_offered"], m["break_started"] = len(o), sum(x["outcome"] == "completed" for x in o)
    t = [x for d in log[lo:hi] for x in d["offers"] if x.get("where") == "break" and x.get("slot") == "main"]
    m["ideas_shown"], m["ideas_done"] = len(t), sum(x["outcome"] == "completed" for x in t)
    m["pause_shown"] = sum(d["pause"]["shown"] for d in log[lo:hi]); m["pause_swapped"] = sum(d["pause"]["swapped"] for d in log[lo:hi])
    m["gaps"] = nudge_gap(log, lo, hi)
    return m


RATIOS = {"checkin_rate": ("checkins", None), "break_start_rate": ("break_started", "break_offered"),
          "r1_break_start_rate": ("r1_started", "r1_offered"), "break_ideas_done_rate": ("ideas_done", "ideas_shown"),
          "pause_swap_rate": ("pause_swapped", "pause_shown")}


def pooled(ms, name):
    a, b = RATIOS[name]
    num = sum(m[a] for m in ms)
    den = sum(m[b] for m in ms) if b else 9 * len(ms)
    return num / den if den else float("nan")


def monte_carlo(key, n=500, boot=1000):
    """n different simulated fortnights, each run with learning off and on over the SAME days (paired)."""
    off, on, learn_day = [], [], []
    for seed in range(1, n + 1):
        a, b = run(key, False, seed=seed), run(key, True, seed=seed)
        off.append(run_metrics(a)); on.append(run_metrics(b))
        hist = []
        for i, d in enumerate(b):
            if ai.learn(hist, d["date"])["learning_on"]:
                learn_day.append(i + 1); break
            hist.append(d)
    r = random.Random(1)
    out = {}
    for name in RATIOS:
        diffs = []
        for _ in range(boot):
            idx = [r.randrange(n) for _ in range(n)]
            diffs.append(pooled([on[i] for i in idx], name) - pooled([off[i] for i in idx], name))
        diffs.sort()
        out[name] = {"off": round(pooled(off, name), 3), "on": round(pooled(on, name), 3),
                     "diff": round(pooled(on, name) - pooled(off, name), 3),
                     "ci95": [round(diffs[int(0.025 * boot)], 3), round(diffs[int(0.975 * boot)], 3)]}
    out["median_nudge_gap_min"] = {"off": round(statistics.median([g for m in off for g in m["gaps"]])),
                                   "on": round(statistics.median([g for m in on for g in m["gaps"]]))}
    out["breaks_started_per_fortnight"] = {"off": round(sum(m["break_started"] for m in off) / n, 2),
                                           "on": round(sum(m["break_started"] for m in on) / n, 2)}
    out["learning_switched_on"] = {"share_of_runs": round(len(learn_day) / n, 3), "median_day": statistics.median(learn_day)}
    return out


def weekly_curve(key, n=300, weeks=6):
    """How the share of break ideas actually done changes week by week, learning off vs on."""
    out = {"off": [], "on": []}
    logs = {m: [run(key, f, seed=s, days=7 * weeks) for s in range(1, n + 1)] for m, f in (("off", False), ("on", True))}
    for m in out:
        for w in range(weeks):
            ms = [run_metrics(l, 7 * w, 7 * w + 7) for l in logs[m]]
            out[m].append({"week": w + 1, "ideas_done_rate": round(pooled(ms, "break_ideas_done_rate"), 3),
                           "break_start_rate": round(pooled(ms, "break_start_rate"), 3),
                           "checkin_rate": round(sum(x["checkins"] for x in ms) / (7 * n), 3)})
    return out


FAVOURITE = {"aanya": "stretch", "rohan": "walk", "meher": "breathe"}   # each persona's best-liked idea (personas.json)


def favourite_in_top3(key, n=200, days=42):
    """How often the persona's favourite idea is in their learned top 3 after 6 weeks, and how often it was shown."""
    hits, shown = 0, 0
    for s in range(1, n + 1):
        log = run(key, True, seed=s, days=days)
        st = ai.learn(log[:-1], log[-1]["date"])
        hits += FAVOURITE[key] in st["activity_order"][:3]
        shown += st["activity_scores"][FAVOURITE[key]]["shown"]
    return {"idea": FAVOURITE[key], "share_in_top3": round(hits / n, 3), "avg_times_shown": round(shown / n, 2)}


if __name__ == "__main__":
    results = {"note": "Days 6 to 14 only (after the 5-day learning period). 500 simulated fortnights per persona. SIMULATED data.", "runs": 500}
    for key in P["personas"]:
        ov = AANYA_DAY14 if key == "aanya" else None
        a = run(key, False, ov)
        b = run(key, True, ov)
        json.dump(b, open(os.path.join(OUT, f"{key}_example_learning.json"), "w"), default=jsonable, ensure_ascii=False, indent=1)
        json.dump(a, open(os.path.join(OUT, f"{key}_example_no_learning.json"), "w"), default=jsonable, ensure_ascii=False, indent=1)
        results[key] = monte_carlo(key)
        results[key]["weekly_6_weeks"] = weekly_curve(key)
        results[key]["favourite_after_6_weeks"] = favourite_in_top3(key)
        print(key, json.dumps(results[key]))
    json.dump(results, open(os.path.join(OUT, "summary.json"), "w"), indent=1)
