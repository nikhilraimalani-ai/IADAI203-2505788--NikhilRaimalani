"""SVG charts from the simulation results (SIMULATED data). Writes chart-*.svg"""
import json
from html import escape

R = json.load(open("../../ai/results/summary.json"))
EX = json.load(open("../../ai/results/aanya_example_learning.json"))
ON, OFF = "#4547B8", "#D9824A"          # validated pair (dataviz validate_palette.js: all checks pass)
INK, MUTED, GRID, SURF = "#1C1F3B", "#585C78", "#ECE6DA", "#FFFFFF"
NAMES = {"aanya": "Aanya", "rohan": "Rohan", "meher": "Meher"}
F = 'font-family="DM Sans, sans-serif"'


def t(x, y, s, size=13, weight=400, fill=INK, anchor="start", extra=""):
    return f'<text x="{x}" y="{y}" font-size="{size}" font-weight="{weight}" fill="{fill}" text-anchor="{anchor}" {extra}>{escape(str(s))}</text>'


def legend(x, y):
    return (f'<circle cx="{x}" cy="{y}" r="6" fill="{SURF}" stroke="{OFF}" stroke-width="2.5"/>' + t(x + 12, y + 4.5, "Learning off (same rules, fixed defaults)", 13, 400, MUTED)
            + f'<circle cx="{x + 300}" cy="{y}" r="6.5" fill="{ON}" stroke="{SURF}" stroke-width="2"/>' + t(x + 312, y + 4.5, "Learning on (after day 5)", 13, 400, MUTED))


def dumbbell():
    metrics = [("checkin_rate", "Checked in that evening"), ("break_start_rate", "Started the break offered"), ("break_ideas_done_rate", "Break ideas actually done")]
    PW, PH, gap = 360, 200, 40
    W = 3 * PW + 2 * gap + 20
    out = [legend(10, 14)]
    for k, (m, title) in enumerate(metrics):
        x0 = 10 + k * (PW + gap)
        y0 = 50
        out.append(t(x0, y0, title, 15, 700))
        px0, px1 = x0 + 64, x0 + PW - 70
        sx = lambda v: px0 + (px1 - px0) * v
        top, bot = y0 + 22, y0 + 22 + 3 * 46
        for v in (0, .25, .5, .75, 1):
            out.append(f'<line x1="{sx(v)}" y1="{top}" x2="{sx(v)}" y2="{bot}" stroke="{GRID}" stroke-width="1"/>')
            out.append(t(sx(v), bot + 18, f"{int(v * 100)}%", 11.5, 400, MUTED, "middle"))
        for i, p in enumerate(("aanya", "rohan", "meher")):
            d = R[p][m]
            cy = top + 23 + i * 46
            out.append(t(x0, cy + 4.5, NAMES[p], 13.5, 600, INK))
            a, b = sx(d["off"]), sx(d["on"])
            out.append(f'<line x1="{a}" y1="{cy}" x2="{b}" y2="{cy}" stroke="#C9C6DD" stroke-width="3" stroke-linecap="round"/>')
            out.append(f'<circle cx="{a}" cy="{cy}" r="6" fill="{SURF}" stroke="{OFF}" stroke-width="2.5"/>')
            out.append(f'<circle cx="{b}" cy="{cy}" r="6.5" fill="{ON}" stroke="{SURF}" stroke-width="2"/>')
            diff = d["diff"] * 100
            lo, hi = d["ci95"][0] * 100, d["ci95"][1] * 100
            sig = not (lo <= 0 <= hi)
            lab = f"{round(diff):+d} pts" if round(diff) != 0 else "0 pts"
            out.append(t(px1 + 18, cy - 1, lab, 13, 700 if sig else 400, INK if sig else "#9A98AE"))
            fmt = lambda v: "0" if round(v) == 0 else f"{round(v):+d}"
            out.append(t(px1 + 18, cy + 13, f"{fmt(lo)} to {fmt(hi)}", 10.5, 400, MUTED))
    out.append(t(10, 50 + 22 + 3 * 46 + 46, "Days 6 to 14 of 500 simulated fortnights per persona, same days with learning off and on. Right: change in percentage points and its 95% interval (grey = could be zero).", 12, 400, MUTED))
    H = 50 + 22 + 3 * 46 + 56
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" {F}>' + "".join(out) + "</svg>"


def weekly():
    PW, PH, gap = 360, 230, 40
    W = 3 * PW + 2 * gap + 20
    out = [legend(10, 14)]
    lo, hi = .3, .9
    for k, p in enumerate(("aanya", "rohan", "meher")):
        x0 = 10 + k * (PW + gap)
        y0 = 50
        out.append(t(x0, y0, NAMES[p], 15, 700))
        px0, px1, py0, py1 = x0 + 40, x0 + PW - 60, y0 + 20, y0 + PH - 30
        sx = lambda w: px0 + (px1 - px0) * (w - 1) / 5
        sy = lambda v: py1 - (py1 - py0) * (v - lo) / (hi - lo)
        for v in (.3, .5, .7, .9):
            out.append(f'<line x1="{px0}" y1="{sy(v)}" x2="{px1}" y2="{sy(v)}" stroke="{GRID}" stroke-width="1"/>')
            out.append(t(px0 - 8, sy(v) + 4, f"{int(v * 100)}%", 11.5, 400, MUTED, "end"))
        for w in range(1, 7):
            out.append(t(sx(w), py1 + 18, f"wk {w}", 11.5, 400, MUTED, "middle"))
        for mode, col in (("off", OFF), ("on", ON)):
            pts = [(sx(x["week"]), sy(x["ideas_done_rate"])) for x in R[p]["weekly_6_weeks"][mode]]
            out.append(f'<polyline points="{" ".join(f"{a},{b}" for a, b in pts)}" fill="none" stroke="{col}" stroke-width="2" stroke-linejoin="round" stroke-linecap="round"/>')
            for a, b in pts:
                if mode == "on":
                    out.append(f'<circle cx="{a}" cy="{b}" r="4.5" fill="{ON}" stroke="{SURF}" stroke-width="2"/>')
                else:
                    out.append(f'<circle cx="{a}" cy="{b}" r="4" fill="{SURF}" stroke="{OFF}" stroke-width="2"/>')
            lastv = R[p]["weekly_6_weeks"][mode][-1]["ideas_done_rate"]
            other = R[p]["weekly_6_weeks"]["off" if mode == "on" else "on"][-1]["ideas_done_rate"]
            dy = (-7 if lastv >= other else 13) if abs(lastv - other) < .06 else 4
            out.append(t(px1 + 8, sy(lastv) + dy, f"{lastv * 100:.0f}%", 12.5, 700, INK))
    out.append(t(10, 50 + PH + 10, "Share of the break ideas shown on the break screen that the user actually did, week by week. Learning switches on at day 6 (300 simulated 6-week runs per persona).", 12, 400, MUTED))
    H = 50 + PH + 22
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" {F}>' + "".join(out) + "</svg>"


def fortnight():
    """Aanya's example fortnight: when the check-in nudge went out vs when she really checked in, and her mood."""
    W, H = 1180, 300
    out = []
    px0, px1 = 120, W - 40
    n = len(EX)
    sx = lambda i: px0 + (px1 - px0) * i / (n - 1)
    # time panel
    ty0, ty1 = 40, 170
    tmin, tmax = 21 * 60, 22 * 60 + 20
    sy = lambda m: ty1 - (ty1 - ty0) * (m - tmin) / (tmax - tmin)
    out.append(t(0, 20, "Check-in time", 14, 700))
    for m in (21 * 60, 21 * 60 + 20, 21 * 60 + 40, 22 * 60, 22 * 60 + 20):
        out.append(f'<line x1="{px0}" y1="{sy(m)}" x2="{px1}" y2="{sy(m)}" stroke="{GRID}"/>')
        out.append(t(px0 - 10, sy(m) + 4, f"{m // 60 - 12}:{m % 60:02d} pm", 11.5, 400, MUTED, "end"))
    x6 = (sx(4) + sx(5)) / 2
    out.append(f'<line x1="{x6}" y1="{ty0 - 14}" x2="{x6}" y2="{H - 30}" stroke="#B4B3F2" stroke-width="1.5" stroke-dasharray="4 4"/>')
    out.append(t(x6 + 8, ty0 - 4, "learning switches on (day 6)", 12, 700, ON))
    nud = []
    for i, d in enumerate(EX):
        h, m = map(int, d["nudge_time"].split(":"))
        nud.append((sx(i), sy(h * 60 + m)))
    step = []
    for i, (a, b) in enumerate(nud):
        if i:
            step.append((a, nud[i - 1][1]))
        step.append((a, b))
    out.append(f'<polyline points="{" ".join(f"{a},{b}" for a, b in step)}" fill="none" stroke="{ON}" stroke-width="2"/>')
    for i, d in enumerate(EX):
        if d["checkin_time"]:
            h, m = map(int, d["checkin_time"].split(":"))
            out.append(f'<circle cx="{sx(i)}" cy="{sy(h * 60 + m)}" r="5" fill="{SURF}" stroke="{OFF}" stroke-width="2.5"/>')
        else:
            out.append(t(sx(i), ty1 - 4, "×", 15, 700, MUTED, "middle"))
    out.append(t(sx(1) + 10, ty1 - 6, "missed", 11, 400, MUTED))
    out.append(f'<line x1="{px1 - 400}" y1="18" x2="{px1 - 374}" y2="18" stroke="{ON}" stroke-width="2"/>' + t(px1 - 366, 22, "check-in nudge sent", 12.5, 400, MUTED))
    out.append(f'<circle cx="{px1 - 200}" cy="{18}" r="5" fill="{SURF}" stroke="{OFF}" stroke-width="2.5"/>' + t(px1 - 189, 22, "when she really checked in", 12.5, 400, MUTED))
    # mood + break row
    MC = {1: "#CBC6E6", 2: "#B9CDEB", 3: "#BFE0CF", 4: "#D6E8B8", 5: "#F4D58D"}
    my = 214
    out.append(t(0, my + 5, "Mood", 14, 700))
    out.append(t(0, my + 44, "Break done", 14, 700))
    for i, d in enumerate(EX):
        x = sx(i)
        if d["mood"]:
            out.append(f'<circle cx="{x}" cy="{my}" r="14" fill="{MC[d["mood"]]}"/>' + t(x, my + 5, d["mood"], 13, 700, INK, "middle"))
        else:
            out.append(f'<circle cx="{x}" cy="{my}" r="13" fill="none" stroke="#D9D1C2" stroke-width="1.5" stroke-dasharray="3 3"/>')
        if d["break_done"]:
            out.append(f'<path d="M{x},{my + 50} C{x - 9},{my + 46} {x - 9},{my + 34} {x},{my + 30} C{x + 9},{my + 34} {x + 9},{my + 46} {x},{my + 50} Z" fill="#2D6A4F"/>')
        else:
            out.append(t(x, my + 45, "·", 16, 700, "#C9C2B3", "middle"))
        lab = d["date"][8:10] + (" Nov" if d["date"][5:7] == "11" else " Dec")
        out.append(t(x, H - 8, lab, 11.5, 400, MUTED, "middle"))
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" {F}>' + "".join(out) + "</svg>"


if __name__ == "__main__":
    for name, fn in (("dumbbell", dumbbell), ("weekly", weekly), ("fortnight", fortnight)):
        open(f"chart-{name}.svg", "w").write(fn())
