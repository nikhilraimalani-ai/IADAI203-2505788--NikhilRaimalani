"""Hand-laid flowcharts as SVG (exact coordinates, so no crossing lines). Writes planner.svg and live.svg."""
from html import escape

INK, MUTED, LINE = "#1C1F3B", "#585C78", "#8E8CB8"
STY = {
    "start": ("#4547B8", "#4547B8", "#FFFFFF"),
    "step": ("#FFFFFF", "#D9D1C2", INK),
    "learn": ("#ECECFC", "#B4B3F2", INK),
    "q": ("#F3EEE4", "#D9D1C2", INK),
    "safe": ("#FCEBDD", "#F2BE95", INK),
    "break": ("#E4F0E6", "#9CC7AE", INK),
    "plan": ("#E5EFF8", "#9EC3E8", INK),
    "stop": ("#F3EEE4", "#D9D1C2", MUTED),
}


class Chart:
    def __init__(s):
        s.el, s.nodes = [], {}

    def box(s, id, x, y, w, h, lines, kind="step", diamond=False, dashed=False):
        fill, stroke, col = STY[kind]
        s.nodes[id] = (x, y, w, h)
        if diamond:
            cx, cy = x + w / 2, y + h / 2
            s.el.append(f'<polygon points="{cx},{y} {x + w},{cy} {cx},{y + h} {x},{cy}" fill="{fill}" stroke="{stroke}" stroke-width="1.5"/>')
        else:
            s.el.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{fill}" stroke="{stroke}" stroke-width="1.5"'
                        + (' stroke-dasharray="5 4"' if dashed else "") + "/>")
        n = len(lines)
        lh = 19
        y0 = y + h / 2 - (n - 1) * lh / 2 + 5
        for i, ln in enumerate(lines):
            bold = ln.startswith("**")
            t = ln.strip("*")
            small = ln.startswith("~")
            if small:
                t = ln[1:]
            c = col if not small else (MUTED if kind not in ("start",) else "#DADAF7")
            s.el.append(f'<text x="{x + w / 2}" y="{y0 + i * lh}" text-anchor="middle" font-size="{12.5 if small else 15}" '
                        f'font-weight="{700 if bold else 400}" fill="{c}">{escape(t)}</text>')

    def mid(s, id, side):
        x, y, w, h = s.nodes[id]
        return {"t": (x + w / 2, y), "b": (x + w / 2, y + h), "l": (x, y + h / 2), "r": (x + w, y + h / 2)}[side]

    def path(s, pts, label=None, lpos=None, arrow=True, color=LINE):
        d = "M" + " L".join(f"{a},{b}" for a, b in pts)
        s.el.append(f'<path d="{d}" fill="none" stroke="{color}" stroke-width="1.8"' + (' marker-end="url(#ar)"' if arrow else "") + "/>")
        if label:
            lx, ly = lpos
            s.el.append(f'<text x="{lx}" y="{ly}" font-size="13" font-weight="700" fill="{MUTED}">{label}</text>')

    def dot(s, x, y):
        s.el.append(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{LINE}"/>')

    def svg(s, w, h):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" font-family="DM Sans, sans-serif">'
                '<defs><marker id="ar" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
                f'<path d="M0,0 L10,5 L0,10 z" fill="{LINE}"/></marker></defs>' + "".join(s.el) + "</svg>")


def planner():
    c = Chart()
    SX, SW = 40, 400            # spine column
    AX, AW = 520, 360           # action column
    cx = SX + SW / 2
    y = 10
    c.box("start", SX, y, SW, 56, ["**Evening check-in", "~mood 1 to 5, plus optional tags"], "start"); y += 56 + 30
    c.box("data", SX, y, SW, 64, ["**Read today's data", "~screen time · social · long sessions", "~pickups · deadline · timetable · sleep goal"]); y += 64 + 30
    c.box("learn", SX, y, SW, 64, ["**Load what it has learned (day 6+)", "~idea order · heavy-day line · check-in time", "~which nudges are resting"], "learn"); y += 64 + 30
    for a, b in (("start", "data"), ("data", "learn")):
        c.path([c.mid(a, "b"), c.mid(b, "t")])

    def decision(qid, qlines, aid, alines, akind, ah=64):
        nonlocal y
        c.box(qid, SX, y, SW, 96, qlines, "safe" if qid == "s1q" else "q", diamond=True)
        c.box(aid, AX, y + 48 - ah / 2, AW, ah, alines, akind)
        c.path([c.mid(qid, "r"), c.mid(aid, "l")], "yes", (SX + SW + 12, y + 42))
        y += 96

    prev = "learn"
    c.path([c.mid("learn", "b"), (cx, y)])
    decision("s1q", ["Mood 2 or lower on", "3 check-ins in a row?"], "s1", ["**S1 Support card first", "~Tele MANAS 14416 · someone you trust"], "safe")
    j1 = y + 22
    c.path([c.mid("s1", "b"), (AX + AW / 2, j1), (cx, j1)], arrow=False); c.dot(cx, j1)
    c.path([c.mid("s1q", "b"), (cx, j1 + 26)], "no", (cx + 8, j1 - 6))
    y = j1 + 26
    decision("r1q", ["Mood below 3 AND", "over 2 h on screens?"], "r1", ["**R1 20-min phone-free break", "~your top 3 ideas + 1 optional new idea", "~(G5: skipped 3 times in a row → rests 3 days)"], "break", 78)
    r1b = c.mid("r1", "b")
    c.path([c.mid("r1q", "b"), (cx, y + 26)], "no", (cx + 8, y + 18))
    y += 26
    decision("r2q", ["Mood exactly 3 AND over", "your heavy-day line?"], "r2", ["**R2 5-min break", "~the one idea you do most", "~(G5 applies here too)"], "break", 78)
    j2 = y + 26
    far = AX + AW + 26
    # R1 returns on the far-right channel, R2 drops straight down; both join the spine at j2
    c.path([r1b, (r1b[0], r1b[1] + 14), (far, r1b[1] + 14), (far, j2), (cx, j2)], arrow=False)
    c.path([c.mid("r2", "b"), (AX + AW / 2, j2)], arrow=False)
    c.dot(cx, j2)
    c.path([c.mid("r2q", "b"), (cx, j2 + 26)], "no", (cx + 8, j2 - 6))
    y = j2 + 26
    decision("r4q", ["Deadline in 7 days AND 25+", "free min before wind-down?"], "r4", ["**R4 No-scroll focus block", "~fills the gap, 25 to 45 min"], "plan")
    j3 = y + 22
    c.path([c.mid("r4", "b"), (AX + AW / 2, j3), (cx, j3)], arrow=False); c.dot(cx, j3)
    c.path([c.mid("r4q", "b"), (cx, j3 + 26)], "no", (cx + 8, j3 - 6))
    y = j3 + 26
    decision("r5q", ["Over 5 h, late on 3 of the", "last 5 nights, or own cut-off?"], "r5", ["**R5 / R11 Wind-down", "~1 h before sleep, or your own cut-off", "~never cuts into a break"], "plan", 78)
    j4 = y + 22
    c.path([c.mid("r5", "b"), (AX + AW / 2, j4), (cx, j4)], arrow=False); c.dot(cx, j4)
    c.path([c.mid("r5q", "b"), (cx, j4 + 26)], "no", (cx + 8, j4 - 6))
    y = j4 + 26
    steps = [("ex", ["**Extras, outside the plan", "~R6 pause cards on if over social budget · R9 digest", "~R7 20-20-20 tip · R8 habit idea"], "step", 70),
             ("g3", ["**G3 Keep it small", "~max 3 items: support › break › focus › wind-down"], "step", 56),
             ("why", ["**Write “Why this plan?”", "~only from the rules that fired, in plain words"], "step", 56),
             ("show", ["**Show the plan (screen 06)", "~every item can be skipped"], "start", 56),
             ("log", ["**Log what the user did", "~started · skipped · ideas ticked → learning tomorrow"], "learn", 56)]
    last = None
    for id_, lines, kind, h in steps:
        c.box(id_, SX, y, SW, h, lines, kind)
        if last:
            c.path([c.mid(last, "b"), c.mid(id_, "t")])
        last = id_
        y += h + 28
    # loop back arrow from log to learn (learning)
    lx = SX - 22
    lb = c.mid("log", "l"); ll = c.mid("learn", "l")
    c.path([lb, (lx, lb[1]), (lx, ll[1]), ll], color="#B4B3F2")
    c.el.append(f'<text x="{lx - 8}" y="{(lb[1] + ll[1]) / 2}" font-size="13" font-weight="700" fill="#4547B8" transform="rotate(-90 {lx - 8} {(lb[1] + ll[1]) / 2})" text-anchor="middle">next evening</text>')
    return c.svg(AX + AW + 50, y - 10)


def live():
    c = Chart()
    W = 300
    # left: push notifications
    X1, X2 = 14, 420
    c.box("t", X1, 10, W, 82, ["**A push notification is due", "~C1 check-in time · R3 50 min straight", "~R11 15 min to your cut-off"], "start")
    y = 122
    qs = [("q1", ["Quiet hours or", "a study block? (G1)"], "not sent"),
          ("q2", ["Already 3 today?", "(G2)"], "not sent"),
          ("q3", ["Ignored 3 times", "in a row? (G5)"], "rest it for 3 days")]
    prev = "t"
    for qid, lines, res in qs:
        c.box(qid, X1, y, W, 92, lines, "q", diamond=True)
        c.path([c.mid(prev, "b"), c.mid(qid, "t")], "no" if prev != "t" else None, (X1 + W / 2 + 8, y - 8))
        c.box(qid + "r", X1 + W + 34, y + 22, 140, 48, ["~" + res], "stop")
        c.path([c.mid(qid, "r"), c.mid(qid + "r", "l")], "yes", (X1 + W + 6, y + 38))
        prev = qid
        y += 92 + 34
    c.box("send", X1, y, W, 64, ["**Send it", "~always with an action and “Not now”"], "break")
    c.path([c.mid(prev, "b"), c.mid("send", "t")], "no", (X1 + W / 2 + 8, y - 8))
    y += 64 + 30
    c.box("logp", X1, y, W, 56, ["**Log: acted or ignored", "~feeds G5 and learning"], "learn")
    c.path([c.mid("send", "b"), c.mid("logp", "t")])
    h1 = y + 56
    # right: pause card
    X = 540
    c.box("p", X, 10, W, 82, ["**You open an app", "~e.g. Instagram during a focus block"], "start")
    y = 122
    qs = [("p1", ["One of the apps", "you picked? (G4)"], "opens normally", "no"),
          ("p2", ["In a focus or study block,", "after 11 pm or past cut-off?"], "opens normally", "no"),
          ("p3", ["Card shown in the", "last 30 min? (G4)"], "opens normally", "yes")]
    prev = "p"
    for i, (qid, lines, res, branch) in enumerate(qs):
        c.box(qid, X, y, W, 92, lines, "q", diamond=True)
        if prev != "p":
            c.path([c.mid(prev, "b"), c.mid(qid, "t")], "no" if qs[i - 1][3] == "yes" else "yes", (X + W / 2 + 8, y - 8))
        else:
            c.path([c.mid(prev, "b"), c.mid(qid, "t")])
        c.box(qid + "r", X + W + 34, y + 22, 140, 48, ["~" + res], "stop")
        c.path([c.mid(qid, "r"), c.mid(qid + "r", "l")], branch, (X + W + 6, y + 38))
        prev = qid
        y += 92 + 34
    c.box("card", X, y, W, 82, ["**Pause card", "~short countdown, then 3 swaps in your", "~learned order + “Open anyway”"], "safe")
    c.path([c.mid(prev, "b"), c.mid("card", "t")], "no", (X + W / 2 + 8, y - 8))
    y += 82 + 30
    c.box("logc", X, y, W, 56, ["**Log the choice, no judgement", "~no second card for 30 minutes"], "learn")
    c.path([c.mid("card", "b"), c.mid("logc", "t")])
    return c.svg(X + W + 34 + 140 + 6, max(h1, y + 56) + 12)


if __name__ == "__main__":
    open("planner.svg", "w").write(planner())
    open("live.svg", "w").write(live())
