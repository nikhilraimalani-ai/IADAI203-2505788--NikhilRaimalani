"""Builds simulator/index.html: one self-contained page with rules.json, engine.js and the simulated histories inlined."""
import json, os
HERE = os.path.dirname(os.path.abspath(__file__))
AI = os.path.join(HERE, "..", "ai")
P = json.load(open(os.path.join(AI, "personas.json"), encoding="utf-8"))
DLN = {"aanya": "IA", "rohan": "lab report", "meher": "maths pre-board"}


def night(t):
    h, m = map(int, t.split(":"))
    x = h * 60 + m
    return x + 1440 if x < 720 else x


data = {"personas": {}, "presets": []}
for key, p in P["personas"].items():
    log = json.load(open(os.path.join(AI, "results", f"{key}_example_learning.json"), encoding="utf-8"))
    keep = ("date", "mood", "screen_min", "late_night_min", "checkin_time", "offers", "break_done")
    data["personas"][key] = {"name": p["name"], "profile": p["profile"], "deadline_name": DLN[key],
                             "log": [{k: d.get(k) for k in keep} for d in log]}

    def preset(label, i):
        d = log[i]
        data["presets"].append({"label": label, "persona": key, "day": i + 1, "mood": d["mood"] or 3,
                                "screen_min": d["screen_min"], "social_min": d["social_min"],
                                "s40": sum(1 for s in d["sessions"] if s >= 40), "pickups": d["pickups"],
                                "deadline_days": d["deadline"]["days"] if d["deadline"] else None,
                                "deadline_name": d["deadline"]["name"] if d["deadline"] else DLN[key],
                                "ck": night(d["checkin_time"] or d["nudge_time"])})
    if key == "aanya":
        preset("Aanya · 7 Dec (prototype)", 13)
        preset("Aanya · day 3, no learning yet", 2)
    else:
        last = max(i for i, d in enumerate(log) if d["mood"] is not None)
        preset(f"{p['name']} · {log[last]['date'][8:10].lstrip('0')} Dec, learning on", last)

html = open(os.path.join(HERE, "template.html"), encoding="utf-8").read()
html = html.replace("/*RULES*/", open(os.path.join(AI, "rules.json"), encoding="utf-8").read().strip())
html = html.replace("/*ENGINE*/", open(os.path.join(AI, "engine.js"), encoding="utf-8").read())
html = html.replace("/*DATA*/", json.dumps(data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))
open(os.path.join(HERE, "index.html"), "w", encoding="utf-8").write(html)
print("index.html", len(html) // 1024, "KB;", [p["label"] for p in data["presets"]])
