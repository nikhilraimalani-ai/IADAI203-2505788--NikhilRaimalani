"""
Checks that engine.js (web simulator) gives exactly the same answers as mindpatch_ai.py.
Runs ~6,000 cases: every planner call from 180 simulated fortnights, plus random edge inputs and live-nudge checks.
Run: python parity_test.py   (needs Node.js)
"""
import json, random, subprocess, os
from datetime import date, timedelta
import mindpatch_ai as ai
import simulate as S

HERE = os.path.dirname(os.path.abspath(__file__))


def iso(o):
    if isinstance(o, date):
        return o.isoformat()
    if isinstance(o, tuple):
        return list(o)
    raise TypeError(type(o))


def strip_hist(h):
    keep = ("date", "mood", "screen_min", "late_night_min", "checkin_time", "offers", "break_done")
    return [{k: d.get(k) for k in keep} for d in h]


cases = []
r = random.Random(42)
for key, p in S.P["personas"].items():
    prof = p["profile"]
    for seed in range(1, 61):
        log = S.run(key, True, seed=seed)
        for i, d in enumerate(log):
            hist = strip_hist(log[:i])
            if d["mood"] is not None:
                day = {k: d[k] for k in ("date", "mood", "screen_min", "social_min", "sessions", "pickups", "checkin_time", "deadline")}
                cases.append({"kind": "plan", "day": day, "profile": prof, "history": hist})
            # random edge inputs on the same history
            day = {"date": d["date"], "mood": r.randint(1, 5), "screen_min": r.choice([0, 119, 120, 121, 299, 300, 301, r.randint(0, 720)]),
                   "social_min": r.choice([0, 29, 30, 31, r.randint(0, 300)]), "sessions": [r.randint(10, 80) for _ in range(r.randint(0, 6))],
                   "pickups": r.choice([79, 80, r.randint(0, 200)]),
                   "checkin_time": r.choice(["17:00", "18:00", "20:59", "21:00", "21:41", "22:25", "23:10", "23:59", "00:30", "01:00"]),
                   "deadline": r.choice([None, {"name": "IA", "days": r.randint(-1, 9), "due": "Friday"}])}
            cases.append({"kind": "plan", "day": day, "profile": prof, "history": hist})
            for nk in ("C1", "R3", "pause"):
                t = r.randint(0, 1439)
                cases.append({"kind": "live", "nudge": nk, "t": t, "profile": prof, "today": d["date"], "sent": r.randint(0, 4),
                              "last_pause": r.choice([None, t - r.randint(0, 60)]), "history": hist,
                              "app": r.choice(prof["pause_apps"] + ["Maps"]), "in_focus": r.random() < 0.3})

json.dump(cases, open("/tmp/parity_cases.json", "w"), default=iso, ensure_ascii=False)

# Python answers (dates back to date objects)
def todate(h):
    return [dict(x, date=date.fromisoformat(x["date"]) if isinstance(x["date"], str) else x["date"]) for x in h]

py = []
for c in json.load(open("/tmp/parity_cases.json")):
    hist = todate(c["history"])
    if c["kind"] == "plan":
        day = dict(c["day"], date=date.fromisoformat(c["day"]["date"]))
        out = ai.build_plan(day, c["profile"], hist)
        out.pop("date", None)
        py.append(out)
    else:
        py.append(list(ai.live_nudge(c["nudge"], c["t"], c["profile"], date.fromisoformat(c["today"]), c["sent"], c["last_pause"],
                                     hist, app=c["app"], in_focus=c["in_focus"])))
py = json.loads(json.dumps(py, default=iso, ensure_ascii=False))

js_src = r"""
const ai = require('./engine.js'); const fs = require('fs');
const cases = JSON.parse(fs.readFileSync('/tmp/parity_cases.json', 'utf8'));
const out = cases.map(c => c.kind === 'plan' ? ai.buildPlan(c.day, c.profile, c.history)
  : ai.liveNudge(c.nudge, c.t, c.profile, c.today, c.sent, c.last_pause, c.history, c.app, c.in_focus));
fs.writeFileSync('/tmp/parity_js.json', JSON.stringify(out));
"""
subprocess.run(["node", "-e", js_src], cwd=HERE, check=True)
js = json.load(open("/tmp/parity_js.json"))


def norm(o):
    if isinstance(o, float) and o.is_integer():
        return int(o)
    if isinstance(o, dict):
        return {k: norm(v) for k, v in o.items()}
    if isinstance(o, list):
        return [norm(v) for v in o]
    return o


bad = [i for i, (a, b) in enumerate(zip(py, js)) if norm(a) != norm(b)]
n_plan = sum(c["kind"] == "plan" for c in cases)
print(f"{len(cases)} cases ({n_plan} plans, {len(cases) - n_plan} live nudges): {len(cases) - len(bad)} match, {len(bad)} differ")
for i in bad[:3]:
    a, b = norm(py[i]), norm(js[i])
    for k in (a if isinstance(a, dict) else {}):
        if a[k] != b.get(k):
            print(" case", i, k, "\n  py:", a[k], "\n  js:", b.get(k))
    if not isinstance(a, dict):
        print(" case", i, a, b)
raise SystemExit(1 if bad else 0)
