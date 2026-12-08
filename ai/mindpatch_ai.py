"""
MindPatch AI logic (Stage 4)

A small, explainable rule engine plus simple on-device learning.
- build_plan()  : the evening AI Detox Planner (what screen 06 shows)
- live_nudge()  : decides if a push notification or pause card is allowed right now
- learn()       : what the app has learned from the user's own history (switches on after 5 days)

All thresholds and copy live in rules.json so the rules can be read and changed without touching code.
No data leaves the phone: every function here only uses the user's own history.
"""
import json, math, os, statistics
from datetime import date, timedelta

HERE = os.path.dirname(os.path.abspath(__file__))
RULES = json.load(open(os.path.join(HERE, "rules.json"), encoding="utf-8"))
T = RULES["thresholds"]
LIM = RULES["limits"]
ACT = RULES["activities"]
LEARNING_ENABLED = True   # the simulation switches this off to compare "no learning" with "learning"
MOOD_FACE = {1: "😞", 2: "😕", 3: "😐", 4: "🙂", 5: "😄"}


# ---------- time helpers ----------
def mins(hhmm):
    h, m = map(int, hhmm.split(":"))
    return h * 60 + m

def night(t):
    """Put times after midnight at the end of the evening (00:30 -> 24:30) so evenings sort correctly."""
    return t + 1440 if t < 12 * 60 else t

def clock(t):
    t = int(round(t)) % 1440
    h, m = divmod(t, 60)
    return f"{(h % 12) or 12}:{m:02d} {'am' if h < 12 else 'pm'}"

def rnd(x, places=0):
    """Round half up (same as JavaScript's Math.round), so Python and the web simulator always agree."""
    f = 10 ** places
    return math.floor(x * f + 0.5) / f if places else int(math.floor(x + 0.5))

def ceil5(t):
    return int(math.ceil(t / 5.0) * 5)

def hm(minutes):
    return f"{int(minutes) // 60}h {int(minutes) % 60:02d}m"


# ---------- schedule helpers ----------
def study_block_today(profile, weekday):
    for b in profile.get("study_blocks", []):
        if weekday in b["days"]:
            return night(mins(b["start"])), night(mins(b["end"]))
    return None

def in_quiet(profile, t, weekday):
    t = night(t)
    q0, q1 = night(mins(profile["quiet"]["start"])), night(mins(profile["quiet"]["end"]))
    if q1 <= q0:
        q1 += 1440
    if q0 <= t < q1:
        return "quiet hours"
    sb = study_block_today(profile, weekday)
    if sb and sb[0] <= t < sb[1]:
        return "study block"
    return None


# ---------- learning ----------
def _rested(offers, key, today, n=LIM["rest_after_ignored"], days=LIM["rest_days"]):
    """G5/L3: if the last n offers of `key` were all declined or ignored, rest it for `days` days."""
    mine = [o for o in offers if o["key"] == key]
    if len(mine) < n:
        return False
    last = mine[-n:]
    if all(o["outcome"] in ("declined", "ignored") for o in last):
        return (today - last[-1]["date"]).days <= days
    return False

def learn(history, today):
    """Everything MindPatch has learned so far. `history` = list of past day records (oldest first)."""
    logged = [d for d in history if d.get("mood") is not None]
    on = LEARNING_ENABLED and len(history) >= LIM["learning_after_days"] and len(logged) >= LIM["learning_min_checkins"]
    offers = [dict(o, date=d["date"]) for d in history for o in d.get("offers", [])]
    # activity learning uses the break screen only: there each idea is ticked or not on its own.
    # On the pause card you pick ONE option, so not picking one doesn't mean you dislike it.
    ticks = [dict(o, date=d["date"]) for d in history for o in d.get("offers", []) if o.get("where") == "break"]

    # L1: which replacement activities this user actually does
    scores = {}
    for a in ACT:
        shown = [o for o in ticks if o["key"] == a]
        done = [o for o in shown if o["outcome"] == "completed"]
        # starting guess (prior) that the user's own data has to outvote, so a few noisy days can't flip the order
        k, prior = LIM["prior_strength"], RULES["default_activity_prior"][a]
        scores[a] = {"shown": len(shown), "done": len(done), "score": rnd((len(done) + prior * k) / (len(shown) + k), 3)}
    default = RULES["default_activity_order"]
    rested = {k for k in ["break", "focus", "winddown", "digest", "R3", "C1"] if _rested(offers, k, today)}
    explore = None
    if on:
        order = sorted(ACT, key=lambda a: (-scores[a]["score"], default.index(a)))
        # L1b explore: an idea that has never been tried can't be learned about, so the break adds it as an
        # optional 4th line ("New idea") at most twice. It never replaces one of the 3 ideas you already do.
        offered_new = {a: sum(1 for o in offers if o["key"] == "new_idea:" + a) for a in ACT}
        untried = [a for a in default if scores[a]["shown"] < LIM["explore_until_shown"]
                   and offered_new[a] < LIM["explore_until_shown"] and a not in order[:3]]
        untried.sort(key=lambda a: offered_new[a])     # take turns: the idea offered least often goes next
        if untried:
            explore = untried[0]
    else:
        order = list(default)

    # L2: when this user really checks in
    times = [night(mins(d["checkin_time"])) for d in logged if d.get("checkin_time")][-5:]
    checkin = None
    if on and len(times) >= 2:
        checkin = rnd((statistics.median(times) - 5) / 5.0) * 5

    # L4: what a "heavy" screen day means for this user
    screens = [d["screen_min"] for d in history if d.get("screen_min") is not None][-7:]
    heavy = T["heavy_day_default_min"]
    if on and len(screens) >= 5:
        # can move DOWN for light users ("heavier than your usual"), never above 5 h:
        # heavy use is linked with lower wellbeing whatever your usual is (Przybylski & Weinstein, 2017)
        heavy = min(T["heavy_day_default_min"], max(T["r1_screen_min"], statistics.median(screens) * T["heavy_day_margin"]))

    # L5: weekly insight (a pattern, not proof)
    insight = None
    last = history[-14:]
    after_break, after_none = [], []
    for i in range(len(last) - 1):
        nxt = last[i + 1].get("mood")
        if nxt is None or last[i].get("mood") is None:
            continue
        (after_break if last[i].get("break_done") else after_none).append(nxt)
    k = LIM["insight_min_days_each_group"]
    if on and len(after_break) >= k and len(after_none) >= k:
        diff = statistics.mean(after_break) - statistics.mean(after_none)
        insight = {"diff": rnd(diff, 1), "n_break": len(after_break), "n_none": len(after_none),
                   "show": diff >= LIM["insight_min_difference"]}

    return {"learning_on": on, "days_logged": len(logged), "activity_scores": scores, "activity_order": order, "explore": explore,
            "rested": sorted(rested), "checkin_min": checkin, "heavy_min": rnd(heavy), "insight": insight}


def checkin_time(profile, weekday, state):
    """C1: when to send the evening check-in."""
    if state["checkin_min"] is not None:
        t = state["checkin_min"]
    else:
        t = night(mins(profile["sleep_goal"])) - T["checkin_before_sleep_min"]
        sb = study_block_today(profile, weekday)
        if sb:
            t = max(t, sb[1])
    # never inside quiet hours or a study block: move to the end of it
    sb = study_block_today(profile, weekday)
    if sb and sb[0] <= t < sb[1]:
        t = sb[1]
    return t


def pause_card_options(state):
    """G4 + L1: the pause card always offers one movement, the breathing round and one 'rest' option."""
    order = state["activity_order"]
    move = next(a for a in order if a in ("stretch", "walk"))
    rest = next(a for a in order if a in ("water", "eyes"))
    return [move, "breathe", rest]


# ---------- the planner ----------
def build_plan(day, profile, history, now=None):
    """Evening AI Detox Planner. Returns the plan plus a full trace of which rules fired and why."""
    today = day["date"]
    wd = today.weekday()
    state = learn(history, today)
    now = night(mins(now or day["checkin_time"]))
    mood, screen, social = day["mood"], day["screen_min"], day["social_min"]
    trace, items, extras = [], [], {}

    def fire(rid, ok, reason):
        trace.append({"rule": rid, "fired": bool(ok), "reason": reason})
        return ok

    # S1 safety first (G6): looks at the last two check-ins plus today
    recent = [d.get("mood") for d in history if d.get("mood") is not None][-(T["support_low_days"] - 1):] + [mood]
    s1 = len(recent) == T["support_low_days"] and all(m <= T["low_mood_max"] for m in recent)
    if fire("S1", s1, f"needs mood 2 or lower on 3 check-ins in a row; saw {', '.join(map(str, recent))}"):
        items.append({"rule": "S1", "kind": "support", "title": "Talk to someone", "time": None,
                      "detail": "Tele MANAS 14416 is free and open 24/7. Or message someone you trust.", "actions": ["See who to talk to", "Not now"]})

    start = ceil5(now)
    sb = study_block_today(profile, wd)
    if sb and sb[0] <= start < sb[1]:
        start = sb[1]
    sleep = night(mins(profile["sleep_goal"]))
    cutoff = night(mins(profile["cutoff"])) if profile.get("cutoff") else None
    wind_at = (cutoff if cutoff else sleep - T["winddown_before_sleep_min"])
    t = start

    # R1 / R2: the break
    r1 = mood < T["okay_mood"] and screen > T["r1_screen_min"]
    fire("R1", r1, f"needs mood below 3 and over 2h 00m on screens; saw mood {mood}, {hm(screen)}")
    r2 = (not r1) and mood == T["okay_mood"] and screen > state["heavy_min"]
    fire("R2", r2, "skipped: R1 already gives a longer break" if r1 else
         f"needs mood exactly 3 and over {hm(state['heavy_min'])} on screens; saw mood {mood}, {hm(screen)}")
    if (r1 or r2) and "break" in state["rested"]:
        trace.append({"rule": "G5", "fired": True, "reason": "break was skipped 3 times in a row, resting it for 3 days"})
        r1 = r2 = False
    if r1 or r2:
        length = 20 if r1 else 5
        acts = state["activity_order"][:3] if r1 else state["activity_order"][:1]
        title = "Phone-free break" if r1 else ACT[acts[0]]["short"]
        if r1 and acts[0] == "walk":
            title = "Tech-free walk"
        items.append({"rule": "R1" if r1 else "R2", "kind": "break", "time": t, "length": length, "title": title,
                      "activities": acts, "new_idea": state["explore"], "detail": ", ".join(ACT[a]["label"] for a in acts),
                      "actions": ["Start break", "Not now"]})
        t += length

    # R4: focus block in the gap before wind-down
    dl = day.get("deadline")
    t = ceil5(t + T["break_buffer_min"])
    gap = wind_at - t
    r4 = bool(dl) and 0 <= dl["days"] <= T["deadline_days"] and gap >= T["focus_min"]
    seen = f"{dl['name']} in {dl['days']} days" if dl else "no deadline"
    fire("R4", r4, f"needs a deadline within 7 days and 25+ free minutes before wind-down; saw {seen}, {max(gap, 0)} free minutes")
    if r4 and "focus" in state["rested"]:
        trace.append({"rule": "G5", "fired": True, "reason": "focus block skipped 3 times in a row, resting it"}); r4 = False
    if r4:
        length = min(T["focus_max"], gap)
        items.append({"rule": "R4", "kind": "focus", "time": t, "length": length, "title": f"No-scroll {dl['name']} block",
                      "detail": f"Social apps pause. Just your {dl['name']} and a timer.", "actions": ["Start"]})

    # R6: social budget
    budget = profile.get("social_budget", 30)
    r6 = social > budget
    fire("R6", r6, f"needs social time over your {budget}-min budget; saw {hm(social)}")
    extras["pause_apps_on"] = profile.get("pause_apps", []) if r6 else []

    # R5 / R11: wind-down or the user's own cut-off
    late = [d.get("late_night_min", 0) >= T["late_night_min"] for d in history[-T["late_nights_window"]:]]
    late_nights = sum(late)
    r5 = screen > T["heavy_day_default_min"] or late_nights >= T["late_nights_needed"] or bool(cutoff)
    fire("R5", r5, f"needs over 5h 00m on screens, late use on 3 of the last 5 nights, or your own cut-off; saw {hm(screen)}, {late_nights} late nights" + (", cut-off set" if cutoff else ""))
    after_break = max([i["time"] + i["length"] for i in items if i["kind"] == "break"] or [start])
    if r5 and wind_at >= start:
        if wind_at < after_break:
            trace.append({"rule": "R5", "fired": True, "reason": f"wind-down moved to {clock(after_break)} so it doesn't cut into the break"})
            wind_at = after_break
        if cutoff:
            items.append({"rule": "R11", "kind": "winddown", "time": cutoff, "title": "Your cut-off",
                          "detail": f"You chose this. Heads-up at {clock(cutoff - T['cutoff_heads_up_min'])}.", "actions": []})
        else:
            items.append({"rule": "R5", "kind": "winddown", "time": wind_at, "title": "Wind-down",
                          "detail": "Phone on charger, an hour before sleep.", "actions": []})
    elif r5:
        trace.append({"rule": "R5", "fired": False, "reason": "wind-down time has already passed tonight"})

    # R9: digest (for tomorrow's study block)
    sb_tom = study_block_today(profile, (wd + 1) % 7) is not None
    r9 = day.get("pickups", 0) >= T["pickups_high"] and sb_tom
    fire("R9", r9, f"needs 80+ pickups and a study block tomorrow; saw {day.get('pickups', 0)} pickups, {'a' if sb_tom else 'no'} study block tomorrow")
    if r9 and "digest" not in state["rested"]:
        extras["digest"] = "Group chats arrive together twice during tomorrow's study block."

    # R7: tip of the day
    n40 = sum(1 for s in day.get("sessions", []) if s >= T["eye_session_min"])
    r7 = n40 >= T["eye_sessions_count"]
    fire("R7", r7, f"needs 3+ sessions of 40+ minutes; saw {n40}")
    extras["tip"] = ("20-20-20 rule", RULES_COPY("R7").format(n=n40)) if r7 else None

    # R8: habit suggestion
    r8 = late_nights >= T["late_nights_needed"]
    fire("R8", r8, f"needs 30+ minutes after 11 pm on 3 of the last 5 nights; saw {late_nights}")
    extras["habit"] = "Phone outside the bedroom" if r8 else None

    # G3: keep the plan small
    priority = {"support": 0, "break": 1, "focus": 2, "winddown": 3}
    items.sort(key=lambda i: (priority[i["kind"]], i["time"] or 0))
    dropped = items[LIM["max_plan_items"]:]
    items = items[:LIM["max_plan_items"]]
    for d in dropped:
        trace.append({"rule": "G3", "fired": True, "reason": f"plan already has 3 items, dropped {d['title']}"})
    items.sort(key=lambda i: (i["time"] is not None, i["time"] or 0))

    return {"date": today.isoformat(), "items": items, "why": why_text(day, items, state),
            "learning_note": learning_note(items, state), "extras": extras,
            "trace": trace, "state": state, "pause_options": pause_card_options(state)}


def RULES_COPY(rid):
    return next(r["copy"] for r in RULES["rules"] if r["id"] == rid)


def why_text(day, items, state):
    """The 'Why this plan?' box. Plain words, built only from what actually fired."""
    kinds = {i["kind"]: i for i in items}
    s = f"You logged {MOOD_FACE[day['mood']]} {day['mood']}/5 and {hm(day['screen_min'])} on screens"
    s += f", {hm(day['social_min'])} of it social." if day["social_min"] else "."
    if "support" in kinds:
        s += " It's been a heavy few days, so talking to someone comes first."
    if "break" in kinds and kinds["break"]["rule"] == "R1":
        s += " When mood is low and screen time is high, a real break helps more than another scroll."
    elif "break" in kinds:
        s += " It's a busier screen day than usual for you, so one short break."
    if "focus" in kinds:
        s += f" You have {article(day['deadline']['name'])} {day['deadline']['name']} due {day['deadline']['due']}, so I kept one focus block."
    if not items:
        s += " Nothing needs fixing tonight. Enjoy your evening."
    return s.replace("0h 00m", "0 min")


def learning_note(items, state):
    """Shown under the break on screen 08: what learning changed, in plain words."""
    b = next((i for i in items if i["kind"] == "break"), None)
    if not b or not state["learning_on"]:
        return "Learning your patterns: ideas are in the starting order for now." if b else None
    s = "Ideas you actually do come first."
    if b.get("new_idea"):
        s += f" One new idea to try: {ACT[b['new_idea']]['short'].lower()}."
    return s


def article(word):
    return "an" if word[:1].upper() in "AEIOU" else "a"


# ---------- live nudges ----------
def live_nudge(kind, t, profile, today, sent_today, last_pause_min, history, app=None, in_focus=False):
    """
    Decide if a push notification (C1, R3, R11) or pause card (R6/G4) may show right now.
    Returns (allowed, reason). Guardrails G1, G2, G4, G5 are checked here.
    """
    wd = today.weekday()
    state = learn(history, today)
    if kind in ("C1", "R3", "R11"):
        q = in_quiet(profile, t, wd)
        if q:
            return False, f"G1: {q}"
        if sent_today >= LIM["max_push_per_day"]:
            return False, "G2: already 3 notifications today"
        if kind in state["rested"]:
            return False, "G5: ignored 3 times in a row, resting"
        return True, "ok"
    if kind == "pause":
        if app not in profile.get("pause_apps", []):
            return False, "G4: not an app you picked"
        cutoff = night(mins(profile["cutoff"])) if profile.get("cutoff") else None
        context = in_focus or in_quiet(profile, t, wd) == "study block" or night(t) >= night(mins(T["late_night_start"])) \
            or (cutoff is not None and night(t) >= cutoff)
        if not context:
            return False, "G4: not in a focus block, study block or late at night"
        if last_pause_min is not None and night(t) - night(last_pause_min) < LIM["pause_cooldown_min"]:
            return False, "G4: pause card shown less than 30 min ago"
        return True, "ok"
    return False, "unknown nudge"
