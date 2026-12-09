"""Stage 4 boards: AI logic simulation."""
import json
from common import page, patch
LOG = json.load(open("../ai/sim/behaviour-log.json"))["rows"]

def box(x, y, w, h, t, s="", fill="#fff", stroke="#2A2342", tc="#2A2342", sc="#5B5475", r=16):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{fill}" stroke="{stroke}" stroke-width="3"/>'
            f'<text x="{x + w / 2}" y="{y + (h / 2 - 3 if s else h / 2 + 7)}" text-anchor="middle" font-family="Fredoka" font-weight="600" font-size="19" fill="{tc}">{t}</text>'
            + (f'<text x="{x + w / 2}" y="{y + h / 2 + 19}" text-anchor="middle" font-family="Nunito" font-weight="700" font-size="14.5" fill="{sc}">{s}</text>' if s else ""))
def dia(cx, cy, w, h, t1, t2=""):
    return (f'<path d="M{cx} {cy - h / 2} L{cx + w / 2} {cy} L{cx} {cy + h / 2} L{cx - w / 2} {cy}Z" fill="#FFF3C4" stroke="#2A2342" stroke-width="3"/>'
            f'<text x="{cx}" y="{cy - 3 if t2 else cy + 6}" text-anchor="middle" font-family="Nunito" font-weight="800" font-size="15.5" fill="#2A2342">{t1}</text>'
            + (f'<text x="{cx}" y="{cy + 16}" text-anchor="middle" font-family="Nunito" font-weight="800" font-size="15.5" fill="#2A2342">{t2}</text>' if t2 else ""))
def ar(d, c="#6C4CF1"): return f'<path d="{d}" fill="none" stroke="{c}" stroke-width="3" marker-end="url(#m)"/>'
def lab(x, y, t, c="#167A4E"): return f'<text x="{x}" y="{y}" font-family="Nunito" font-weight="800" font-size="14" fill="{c}">{t}</text>'

def flow():
    X, DW, DH = 300, 330, 92
    rows = [("S1", "3 low check-ins", "in a row?", "Support card first", "Tele MANAS 14416", "#FFE1E8"),
            ("R1", "Mood below 3 AND", "over 2 h on screens?", "20-min break", "3 learned ideas + 1 new", "#E9E2FF"),
            ("R2", "Mood 3+ AND", "over your goal?", "10-min break", "same ideas", "#E9E2FF"),
            ("R5", "Mood below 3?", "", "Write one good thing", "gratitude prompt", "#FFE6D6"),
            ("R6", "Study left or", "deadline ≤ 3 days?", "25-min focus block", "after the break", "#DDF0FF"),
            ("R4", "Social over", "your budget?", "Pause before social", "5 s, always skippable", "#FFF3C4")]
    g = ['<defs><marker id="m" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="#6C4CF1"/></marker></defs>']
    g.append(box(X - 190, 20, 380, 70, "Evening check-in", "mood · screen · social · time · routine", "#2A2342", "#2A2342", "#fff", "#C9BBFF"))
    g.append(ar(f"M{X} 90 V122"))
    g.append(box(X - 190, 126, 380, 66, "Load what it learned", "only if 5+ days of history", "#DDF6EA"))
    y = 200 + DH / 2 + 22
    g.append(ar(f"M{X} 192 V{y - DH / 2 - 2}"))
    for i, (rid, a, b, t, s, f) in enumerate(rows):
        g.append(dia(X, y, DW, DH, a, b))
        g.append(f'<text x="{X - DW / 2 - 12}" y="{y + 6}" text-anchor="end" font-family="Fredoka" font-weight="600" font-size="18" fill="#5136C9">{rid}</text>')
        g.append(ar(f"M{X + DW / 2} {y} H{X + DW / 2 + 66}")); g.append(lab(X + DW / 2 + 14, y - 8, "yes"))
        g.append(box(X + DW / 2 + 70, y - 34, 270, 68, t, s, f))
        ny = y + DH + 34
        g.append(ar(f"M{X} {y + DH / 2} V{ny - DH / 2 - 2}")); g.append(lab(X + 10, y + DH / 2 + 22, "no / next", "#655E80"))
        if rid == "R1":
            g.append(f'<path d="M{X + DW / 2 + 340} {y} H{X + DW / 2 + 370} V{ny} H{X + DW / 2 + 340}" fill="none" stroke="#C9BBFF" stroke-width="3" stroke-dasharray="7 6"/>')
            g.append(f'<text x="{X + DW / 2 + 380}" y="{y + 8}" font-family="Nunito" font-weight="800" font-size="13.5" fill="#655E80" transform="rotate(90 {X + DW / 2 + 380} {y + 8})">one break max</text>')
        y = ny
    g.append(box(X - 190, y - DH / 2, 380, 66, "R7 · Phone on the charger", "every evening, 30 min before bed", "#F6EEE2"))
    y2 = y - DH / 2 + 66
    g.append(ar(f"M{X} {y2} V{y2 + 30}"))
    g.append(box(X - 230, y2 + 34, 460, 84, "Guardrails G1 to G6", "quiet hours · max 3 items · rests ignored nudges", "#2A2342", "#2A2342", "#fff", "#C9BBFF"))
    g.append(ar(f"M{X} {y2 + 118} V{y2 + 148}"))
    g.append(box(X - 190, y2 + 152, 380, 66, "Plan + \"why\" in plain words", "every item can be skipped", "#E9E2FF"))
    g.append(ar(f"M{X} {y2 + 218} V{y2 + 248}"))
    g.append(box(X - 190, y2 + 252, 380, 66, "Log what you did", "ticks, skips, check-in time", "#DDF6EA"))
    g.append(f'<path d="M{X - 190} {y2 + 285} H40 V159 H{X - 196}" fill="none" stroke="#1E9E66" stroke-width="3" stroke-dasharray="8 6" marker-end="url(#m)"/>')
    g.append(f'<text x="30" y="{(y2 + 285 + 159) / 2}" font-family="Nunito" font-weight="800" font-size="14" fill="#167A4E" transform="rotate(-90 30 {(y2 + 285 + 159) / 2})" text-anchor="middle">next evening it learns from this</text>')
    H = y2 + 330
    svg = f'<svg viewBox="0 0 1000 {H}" width="100%">{"".join(g)}</svg>'
    side = f'''<div style="display:flex;flex-direction:column;gap:24px">
      <div class="card lav"><div class="kick" style="color:#5136C9">Inputs (from the brief)</div><div class="grid g2" style="gap:12px;margin-top:12px">{"".join(f'<div class="card" style="padding:12px 14px;box-shadow:none"><div style="font-size:24px">{e}</div><div class="h3" style="font-size:18px">{t}</div><div class="small muted" style="font-weight:600">{s}</div></div>' for e, t, s in [("🙂", "Mood score", "1 to 5 from the slider"), ("📱", "Screen time", "total, social, by type"), ("🕘", "Time of day", "when you check in"), ("📅", "Routine pattern", "study block, bedtime, deadlines")])}</div></div>
      <div class="card"><div class="kick">Notifications during the day</div><div class="h3" style="margin-top:6px">A nudge is only sent if…</div>
        <ul class="clean" style="margin-top:10px"><li><b>G1</b> it's not quiet hours (11 pm to 7 am) or a study block</li><li><b>G2</b> fewer than 3 were sent today</li><li><b>G5</b> that nudge wasn't ignored 3 times in a row (then it rests 2 days)</li></ul>
        <div class="so">Example: "5-minute breathing break? You've been on screens for 50 minutes straight." at 4:30 pm is sent. The same nudge at 11:20 pm is blocked by G1.</div></div>
      <div class="card mint"><div class="kick" style="color:#167A4E">The six guardrails</div><div class="grid g2" style="gap:10px 18px;margin-top:10px">{"".join(f'<div><b>{a}</b> <span class="small" style="font-weight:600">{b}</span></div>' for a, b in [("G1", "Quiet hours and study blocks"), ("G2", "Max 3 notifications a day"), ("G3", "Max 3 items in a plan"), ("G4", "'Not now' on everything, no guilt words"), ("G5", "Ignored 3× → rests 2 days"), ("G6", "Support card first; learning can't turn it off")])}</div>
        <p class="small" style="font-weight:600;margin-top:12px">Rules decide <i>what</i> to suggest. Guardrails decide whether anything is shown <i>at all</i>. So a learning mistake can make a suggestion less useful, but never pushier.</p></div></div>'''
    body = f'<div class="grid" style="grid-template-columns:1.15fr 1fr;gap:30px;align-items:start"><div class="card" style="padding:22px">{svg}</div>{side}</div>'
    return page("Stage 4", "AI logic", "How Patch makes <em>tonight's plan</em>",
                "A rule-based planner: easy to explain, easy to test, and safe. Rules are checked top to bottom. R1 is the brief's own example rule.", body, "1 · AI flowchart")

PSEUDO = """<span class="c"># runs when the student checks in</span>
<b>function</b> buildPlan(mood, screen, social, now, routine, history):
    learned = <b>if</b> days(history) >= 5 <b>then</b> learn(history) <b>else</b> nothing
    plan = []

    <b>if</b> last 3 moods all <= 2:                        <span class="c"># S1 safety first</span>
        plan.add(supportCard("Tele MANAS 14416"))

    <b>if</b> mood < 3 <b>and</b> screen > 2h:                       <span class="c"># R1 (brief's rule)</span>
        plan.add(break(20 min, at = timeBeforeDip(learned)))
    <b>else if</b> mood >= 3 <b>and</b> screen > goal:              <span class="c"># R2</span>
        plan.add(break(10 min))
    <b>if</b> toughDay(learned) == today: break += 5 min       <span class="c"># L4</span>

    <b>if</b> mood >= 4 <b>and</b> screen <= goal: say("Nice one")  <span class="c"># R3 praise</span>
    <b>if</b> mood < 3: plan.add(gratitudePrompt())            <span class="c"># R5</span>
    <b>if</b> studyLeft(now) <b>or</b> deadline <= 3 days:
        plan.add(focusBlock(25 min))                      <span class="c"># R6</span>
    <b>if</b> social > budget: plan.add(pauseBeforeSocial())   <span class="c"># R4</span>
    plan.add(chargerAtBedtime())                          <span class="c"># R7</span>

    plan = removeQuietHours(plan)                         <span class="c"># G1</span>
    plan = first 3 items of plan                          <span class="c"># G3</span>
    <b>return</b> plan, whyInPlainWords(rulesThatFired)"""

import re as _re
def _align(code, col=56):
    out = []
    for ln in code.split("\n"):
        if '<span class="c">' in ln and not ln.strip().startswith('<span class="c">'):
            a, b = ln.split('<span class="c">', 1); a = a.rstrip()
            vis = len(_re.sub(r"<[^>]+>", "", a)); out.append(a + " " * max(2, col - vis) + '<span class="c">' + b)
        else: out.append(ln)
    return "\n".join(out)
PSEUDO = _align(PSEUDO)
def rules():
    R = [("S1", "Mood ≤ 2 on 3 check-ins in a row", "Support card first (Tele MANAS 14416, someone you trust)", "rose"),
         ("R1", "Mood < 3 and screen > 2 h", "20-min phone-free break with 3 ideas", "lav"), ("R2", "Mood ≥ 3 and screen > goal (4 h)", "10-min break", "lav"),
         ("R3", "Mood ≥ 4 and screen ≤ goal", "Praise, no break", "mint"), ("R4", "Social > budget (60 min)", "5-second pause before social apps", "butter"),
         ("R5", "Mood < 3", "Write one good thing (gratitude)", "peach"), ("R6", "Study time left or deadline ≤ 3 days", "25-min focus block", "sky"), ("R7", "Every evening", "Phone on the charger 30 min before bed", "")]
    table = "".join(f'<div class="card {c}" style="padding:12px 16px;box-shadow:none;display:grid;grid-template-columns:52px 1fr 1fr;gap:12px;align-items:center"><span class="tag" style="background:#fff">{i}</span><span style="font-weight:800;font-size:16.5px">{a}</span><span style="font-weight:600;font-size:16.5px">→ {b}</span></div>' for i, a, b, c in R)
    ex = LOG[8]
    body = f'''<style>pre{{font:600 16.5px/1.55 ui-monospace,"SFMono-Regular",Menlo,monospace;color:#E9E2FF;white-space:pre}}pre b{{color:#FFD95E;font-weight:800}}pre .c{{color:#9FE2C2}}</style>
    <div class="grid" style="grid-template-columns:1.12fr 1fr;gap:30px;align-items:start">
      <div class="card ink" style="padding:28px 30px"><div class="row" style="justify-content:space-between"><div class="kick" style="color:#C9BBFF">Pseudocode</div><span class="pill" style="background:#3A3352;color:#fff">real code: ai/engine.js · 18 tests pass</span></div><pre style="margin-top:14px">{PSEUDO}</pre></div>
      <div style="display:flex;flex-direction:column;gap:12px"><div class="h2">The rules</div>{table}
        <div class="card" style="margin-top:10px"><div class="kick">Worked example · Aanya, Tue 8 Dec (simulated day 9)</div>
         <div class="row" style="gap:18px;margin-top:10px;align-items:flex-start">{patch(2, 90)}<div><p style="font-weight:700">Mood 2 · 5h 50m on screens · social 2h 05m · deadline in 3 days · 8 days of history</p>
         <p class="small" style="margin-top:8px;font-weight:600">Fired: <b>R1</b> (break), <b>R5</b> (gratitude), <b>R6</b> (focus), <b>R4</b>, <b>R7</b>. G3 keeps only the first 3. The break is set for 8:50 pm because learning found her usual dip at about 9:05 pm, and the first idea is the one she ticks most (water).</p></div></div></div></div></div>'''
    return page("Stage 4", "AI logic", "The rules, in <em>plain pseudocode</em>",
                "No machine learning model. Simple if-then rules plus counting patterns, so every suggestion can be explained in one sentence. The same logic runs in the prototype.", body, "2 · Pseudocode and rules")

def learning():
    days = [r["day"] for r in LOG]
    tm = lambda s: None if s is None else (int(s.split(":")[0]) % 12 + 12) * 60 + int(s.split(":")[1][:2])
    brk = [next((tm(p["time"]) for p in r["plan"] if p["id"] in ("R1", "R2")), None) for r in LOG]
    dip = [r["dipTime"] for r in LOG]
    W, H, L, T, B = 820, 330, 70, 20, 50
    x = lambda d: L + (d - 1) / 20 * (W - L - 30)
    ylo, yhi = 20 * 60 + 30, 22 * 60
    y = lambda m: T + (yhi - m) / (yhi - ylo) * (H - T - B)
    grid = "".join(f'<line x1="{L}" x2="{W - 20}" y1="{y(m):.0f}" y2="{y(m):.0f}" stroke="#EFE6D8" stroke-width="2"/><text x="{L - 10}" y="{y(m) + 5:.0f}" text-anchor="end" font-family="Nunito" font-weight="700" font-size="13" fill="#655E80">{(m // 60) - 12}:{m % 60:02d} pm</text>' for m in range(ylo, yhi + 1, 30))
    shade = f'<rect x="{L}" y="{T}" width="{x(5.5) - L:.0f}" height="{H - T - B}" fill="#F3EEE4"/><text x="{(L + x(5.5)) / 2:.0f}" y="{H - B - 12}" text-anchor="middle" font-family="Nunito" font-weight="800" font-size="13" fill="#655E80">learning off</text>'
    dips = "".join(f'<circle cx="{x(d):.0f}" cy="{y(v):.0f}" r="5" fill="#B9B2CB"/>' for d, v in zip(days, dip))
    pts = [(x(d), y(v)) for d, v in zip(days, brk) if v]
    line = "".join(f'<circle cx="{a:.0f}" cy="{b:.0f}" r="7" fill="#6C4CF1" stroke="#fff" stroke-width="2"/>' for a, b in pts)
    xs = "".join(f'<text x="{x(d):.0f}" y="{H - B + 22}" text-anchor="middle" font-family="Nunito" font-weight="700" font-size="12.5" fill="#655E80">{d}</text>' for d in days if d in (1, 5, 6, 10, 15, 21))
    chart1 = f'''<svg viewBox="0 0 {W} {H}" width="100%">{shade}{grid}{dips}{line}{xs}<text x="{W - 20}" y="{H - 6}" text-anchor="end" font-family="Nunito" font-weight="800" font-size="13" fill="#2A2342">day →</text></svg>
      <div class="row small" style="gap:20px;font-weight:700"><span><span style="color:#6C4CF1">●</span> break time in the plan</span><span><span style="color:#B9B2CB">●</span> when her energy dipped</span><span class="muted">no dot = no break needed that day</span></div>'''
    keys = [("walk", "#167A4E", "Walk"), ("water", "#2F7FE0", "Water"), ("stretch", "#C94E19", "Stretch"), ("breathe", "#8C78E8", "Breathing")]
    yl, yh = .2, .7
    y2 = lambda v: T + (yh - v) / (yh - yl) * (H - T - B)
    grid2 = "".join(f'<line x1="{L}" x2="{W - 90}" y1="{y2(v):.0f}" y2="{y2(v):.0f}" stroke="#EFE6D8" stroke-width="2"/><text x="{L - 10}" y="{y2(v) + 5:.0f}" text-anchor="end" font-family="Nunito" font-weight="700" font-size="13" fill="#655E80">{v:.1f}</text>' for v in (.2, .3, .4, .5, .6, .7))
    x2 = lambda d: L + (d - 1) / 20 * (W - L - 110)
    lines = ""
    for k, c, n in keys:
        p = [(x2(r["day"]), y2(r["scores"][k])) for r in LOG]
        lines += f'<path d="M{" L".join(f"{a:.0f} {b:.0f}" for a, b in p)}" fill="none" stroke="{c}" stroke-width="3.5" stroke-linejoin="round"/><text x="{p[-1][0] + 10:.0f}" y="{p[-1][1] + 5 + {"walk": -8, "water": 6, "stretch": -4, "breathe": 14}[k]:.0f}" font-family="Nunito" font-weight="800" font-size="14" fill="{c}">{n}</text>'
    xs2 = "".join(f'<text x="{x2(d):.0f}" y="{H - B + 22}" text-anchor="middle" font-family="Nunito" font-weight="700" font-size="12.5" fill="#655E80">{d}</text>' for d in (1, 5, 10, 15, 21))
    chart2 = f'<svg viewBox="0 0 {W} {H}" width="100%">{grid2}{lines}{xs2}</svg>'
    final = LOG[-1]
    body = f'''<div class="grid g2" style="gap:28px">
      <div class="card"><div class="row" style="justify-content:space-between"><div class="h2">Breaks move to before the dip</div><span class="sim">simulated</span></div>
        <p class="small muted" style="font-weight:600;margin-top:4px">Days 1 to 5 the break came after she'd already crashed (about 9:55 pm). From day 6 the check-in reminder moved to 8:30 pm and the break to about 8:50 pm.</p>{chart1}</div>
      <div class="card"><div class="row" style="justify-content:space-between"><div class="h2">It learns which ideas she does</div><span class="sim">simulated</span></div>
        <p class="small muted" style="font-weight:600;margin-top:4px">Score = (times done + starting guess × 4) ÷ (times shown + 4). Stretching started on top but she rarely did it; walking overtook it by day 10.</p>{chart2}</div></div>
    <div class="grid g4" style="gap:22px;margin-top:26px">{"".join(f'<div class="card {c}"><div class="tag" style="background:#fff">{i}</div><div class="h3" style="margin-top:8px">{h}</div><p class="small" style="font-weight:600;margin-top:6px">{t}</p></div>' for c, i, h, t in [
        ("lav", "L1", "Ideas she does go first", "Plus one untried 'New idea' each time, so the list never gets stuck."), ("peach", "L2", "Breaks before the dip", "Median of the times she felt low; break 15 min before it."),
        ("sky", "L3", "Check-in moves earlier", "Reminder set 30 min before the dip, so the plan arrives in time."), ("butter", "L4", "Hard days get gentler", "Two Sundays rated low (days 7 and 14), so from day 15 Sunday breaks are 5 min longer.")])}</div>
    <div class="card ink" style="margin-top:26px;display:grid;grid-template-columns:auto 1fr 1fr 1fr;gap:28px;align-items:center">{patch(4.4, 110, gear=["glasses"])}
      {"".join(f'<div><div class="h3" style="color:#FFD95E">{h}</div><p class="small" style="color:#E9E2FF;margin-top:6px">{t}</p></div>' for h, t in [("Later: sentiment analysis", "Read the mood of journal entries on the phone itself (nothing uploaded) to spot a low week earlier. Only with a clear opt-in."), ("Later: wearables", "Sleep and heart-rate data could time breaks better than self-reports. Fitness bands are common, but it must stay optional."), ("Later: calendar sync", "Read exam dates and timetables so focus blocks and gentle days happen automatically.")])}</div>'''
    return page("Stage 4", "AI logic", "After 5 days, Patch <em>adapts</em>",
                "21 evenings simulated for Aanya (the engine planned each night using only the days before it). The data is simulated, not from real users, and the full log is in ai/sim/behaviour-log.xlsx.", body, "3 · Learning over time")

BOARDS = {"s4-1-flowchart": flow, "s4-2-rules": rules, "s4-3-learning": learning}
