"""Stage 2 boards: ideate and sketch."""
from common import page, patch

def scamper():
    S = [("S", "Substitute", "Swap the blocker for a <b>better option</b>. Instead of locking Instagram, offer a 20-min break with 3 things to do.", "lav"),
         ("C", "Combine", "Mood logger + screen time = <b>one 10-second check-in</b> that feeds the planner.", "mint"),
         ("A", "Adapt", "Take Forest's growing tree, but make it <b>Patch</b>, who grows and never dies.", "peach"),
         ("M", "Modify", "Shrink the plan to <b>3 things max</b>. Time the break for just before your usual dip.", "sky"),
         ("P", "Put to other use", "Use screen-time data to <b>find your dip time</b>, not to shame your total.", "butter"),
         ("E", "Eliminate", "No red warnings, <b>no streak resets</b>, no feed, no guilt words. Ever.", "rose"),
         ("R", "Reverse", "Flip the hook model: a <b>steady</b> reward, not a slot machine. Patch asks, it never orders.", "lav")]
    cards = "".join(f'<div class="card {c}" style="padding:20px 22px"><div class="row"><div style="width:54px;height:54px;border-radius:16px;background:#fff;display:grid;place-items:center;font-family:Fredoka;font-weight:700;font-size:30px;color:#5136C9;box-shadow:0 4px 0 rgba(42,35,66,.1)">{l}</div><div class="h3">{n}</div></div><p style="font-size:17px;margin-top:12px;font-weight:600">{t}</p></div>' for l, n, t, c in S)
    ideas = [("Mood + screen check-in", 9.0, 2.6, True, 1), ("AI break planner", 8.9, 6.3, True, 1), ("Patch mascot that grows", 7.9, 4.6, True, -1), ("Gratitude prompts", 6.9, 2.2, True, 1), ("Streaks that nap", 7.5, 1.3, True, 1),
             ("Pause before social apps", 7.2, 5.6, True, 1), ("Learns your dip time", 8.0, 7.2, True, 1), ("Support card (Tele MANAS)", 8.4, 0.6, True, 1), ("Friend leaderboard", 3.5, 5, False, 1),
             ("Lock apps completely", 4.5, 6.5, False, 1), ("Daily wellness tips", 6.2, 1.8, True, 1), ("Voice journaling", 5.2, 7.6, False, 1), ("Parent dashboard", 2.5, 6, False, 1), ("Wearable sync", 6.2, 9.1, False, -1), ("Sad-face alerts", 1.8, 2.5, False, 1)]
    W, H = 760, 520
    dots = "".join(f'<g><circle cx="{60 + e / 10 * (W - 90):.0f}" cy="{H - 50 - i / 10 * (H - 80):.0f}" r="11" fill="{"#6C4CF1" if k else "#C9C2D9"}" stroke="#fff" stroke-width="3"/><text x="{60 + e / 10 * (W - 90) + 16 * sd:.0f}" y="{H - 50 - i / 10 * (H - 80) + 5:.0f}" text-anchor="{"start" if sd > 0 else "end"}" font-family="Nunito" font-weight="{800 if k else 600}" font-size="15" fill="{"#2A2342" if k else "#655E80"}">{n}</text></g>' for n, i, e, k, sd in ideas)
    matrix = f'''<svg viewBox="0 0 {W} {H}" width="100%"><rect x="60" y="30" width="{(W - 90) / 2}" height="{(H - 80) / 2}" rx="18" fill="#DDF6EA"/><text x="76" y="{30 + (H - 80) / 2 - 14}" font-family="Fredoka" font-weight="600" font-size="17" fill="#167A4E">Quick wins</text>
      <rect x="{60 + (W - 90) / 2}" y="30" width="{(W - 90) / 2}" height="{(H - 80) / 2}" rx="18" fill="#E9E2FF"/><text x="{76 + (W - 90) / 2}" y="{30 + (H - 80) / 2 - 14}" font-family="Fredoka" font-weight="600" font-size="17" fill="#5136C9">Worth the work</text>
      <line x1="60" y1="{H - 50}" x2="{W - 20}" y2="{H - 50}" stroke="#2A2342" stroke-width="3"/><line x1="60" y1="{H - 50}" x2="60" y2="20" stroke="#2A2342" stroke-width="3"/>
      <text x="{W - 20}" y="{H - 20}" text-anchor="end" font-family="Nunito" font-weight="800" font-size="15" fill="#2A2342">effort →</text><text x="20" y="30" font-family="Nunito" font-weight="800" font-size="15" fill="#2A2342" transform="rotate(-90 20 30)" text-anchor="end">impact for users →</text>{dots}</svg>'''
    body = f'''<div class="grid" style="grid-template-columns:1.25fr 1fr;gap:28px">
      <div><div class="grid g2" style="gap:18px">{cards}<div class="card ink" style="padding:20px 22px;display:flex;align-items:center;gap:14px">{patch(4.8, 80)}<p style="font-weight:700;font-size:17px">I ran SCAMPER on the apps from Stage 1, then sorted 15 ideas by impact and effort.</p></div></div></div>
      <div class="card"><div class="row" style="justify-content:space-between"><div class="h2">Impact vs effort</div><div class="row" style="gap:16px"><span class="pill" style="background:var(--lav)">● chosen</span><span class="pill" style="background:#F1EBE0;color:#655E80">● dropped</span></div></div>
       <div style="margin-top:6px">{matrix}</div>
       <div class="so"><b>Dropped on purpose:</b> leaderboards and parent dashboards add comparison and pressure (Zoya and Kabir would hate them). Hard app locks fail, as Aanya found. Wearables are a "later" idea (Stage 4).</div></div></div>'''
    return page("Stage 2", "Ideate &amp; sketch", "SCAMPER, then <em>pick the best</em>",
                "Ideas came from SCAMPER on existing apps and the 'How might we' questions. 9 of 15 made the cut.", body, "1 · SCAMPER and idea selection")

def flow():
    N = {  # id: (x, y, w, label, sub, fill)
        "notif": (40, 60, 220, "Notification", "\"Quick check-in?\"", "#FFF3C4"),
        "mood": (320, 60, 220, "1 · Mood logger", "slider + tags", "#E9E2FF"),
        "screen": (600, 60, 220, "2 · Screen time", "synced or manual", "#DDF0FF"),
        "ai": (880, 47, 240, "AI planner", "rules + learning", "#2A2342"),
        "plan": (1180, 60, 220, "3 · Tonight's plan", "max 3 items + why", "#E9E2FF"),
        "break": (1460, 60, 200, "Break timer", "breathe + tick ideas", "#DDF6EA"),
        "reward": (1460, 240, 200, "Reward", "sunshine, Patch grows", "#FFF3C4"),
        "support": (1180, 240, 220, "Support card", "if 3 low days", "#FFE1E8"),
        "home": (600, 330, 240, "Today (home)", "hub", "#FFFFFF"),
        "journal": (160, 520, 220, "4 · Journal", "prompt, colour, sticker", "#FFE6D6"),
        "habits": (430, 520, 220, "5 · Habits", "streaks, badges, goals", "#DDF6EA"),
        "tips": (700, 520, 200, "Daily tips", "swipe cards", "#FFF3C4"),
        "learn": (950, 520, 220, "What Patch learned", "patterns, reset", "#E9E2FF"),
        "you": (1220, 520, 200, "You / settings", "quiet hours, data", "#DDF0FF"),
    }
    E = [("notif", "mood"), ("mood", "screen"), ("screen", "ai"), ("ai", "plan"), ("plan", "break"), ("break", "reward"), ("ai", "support"), ("reward", "home"), ("home", "journal"), ("home", "habits"), ("home", "tips"), ("home", "learn"), ("home", "you"), ("plan", "home")]
    h = 74
    def c(k, side):
        x, y, w = N[k][0], N[k][1], N[k][2]
        hh = 100 if k == "ai" else h
        return {"r": (x + w, y + hh / 2), "l": (x, y + hh / 2), "b": (x + w / 2, y + hh), "t": (x + w / 2, y)}[side]
    def edge(a, b):
        ax, ay = N[a][0], N[a][1]; bx, by = N[b][0], N[b][1]
        if abs(ay - by) < 40 and bx > ax: p, q = c(a, "r"), c(b, "l")
        elif by > ay: p, q = c(a, "b"), c(b, "t")
        else: p, q = c(a, "l"), c(b, "r")
        if p[0] == q[0] or p[1] == q[1]: d = f"M{p[0]} {p[1]} L{q[0]} {q[1]}"
        elif by > ay: my = (p[1] + q[1]) / 2; d = f"M{p[0]} {p[1]} V{my} H{q[0]} V{q[1] - 4}"
        else: d = f"M{p[0]} {p[1]} H{(p[0] + q[0]) / 2} V{q[1]} H{q[0] + 4}"
        return f'<path d="{d}" fill="none" stroke="#6C4CF1" stroke-width="3.5" marker-end="url(#a)"/>'
    edges = "".join(edge(a, b) for a, b in E if (a, b) != ("plan", "home") and (a, b) != ("reward", "home"))
    edges += f'<path d="M1560 314 V400 H{600 + 240} " fill="none" stroke="#6C4CF1" stroke-width="3.5" marker-end="url(#a)"/>'
    nodes = "".join(f'<g><rect x="{x}" y="{y}" width="{w}" height="{100 if k == "ai" else h}" rx="20" fill="{f}" stroke="{"#2A2342" if f != "#2A2342" else "#2A2342"}" stroke-width="3"/>'
                    f'<text x="{x + w / 2}" y="{y + (44 if k == "ai" else 32)}" text-anchor="middle" font-family="Fredoka" font-weight="600" font-size="21" fill="{"#fff" if f == "#2A2342" else "#2A2342"}">{l}</text>'
                    f'<text x="{x + w / 2}" y="{y + (70 if k == "ai" else 56)}" text-anchor="middle" font-family="Nunito" font-weight="700" font-size="15" fill="{"#C9BBFF" if f == "#2A2342" else "#5B5475"}">{s}</text></g>' for k, (x, y, w, l, s, f) in N.items())
    svg = f'''<svg viewBox="0 0 1700 620" width="100%"><defs><marker id="a" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0 0L10 5L0 10z" fill="#6C4CF1"/></marker></defs>
      <rect x="20" y="20" width="1660" height="170" rx="26" fill="none" stroke="#D9CEF9" stroke-width="3" stroke-dasharray="10 10"/><text x="40" y="208" font-family="Nunito" font-weight="800" font-size="15" fill="#655E80">THE EVENING LOOP · about a minute of phone time</text>
      <rect x="130" y="490" width="1320" height="120" rx="26" fill="none" stroke="#FFC2A1" stroke-width="3" stroke-dasharray="10 10"/><text x="150" y="480" font-family="Nunito" font-weight="800" font-size="15" fill="#A33B0C">BOTTOM TABS · always one tap away</text>
      {edges}{nodes}</svg>'''
    body = f'''<div class="card" style="padding:26px">{svg}</div>
    <div class="grid g4" style="gap:24px;margin-top:26px">{"".join(f'<div class="card {c}"><div class="h3">{h}</div><p class="small" style="font-weight:600;margin-top:6px">{t}</p></div>' for c, h, t in [("lav", "2 taps to a plan", "Mood, then screen time, then the plan. A progress bar shows 'Step 1 of 2'."), ("mint", "Low cognitive load", "One question per screen, max 3 plan items, big buttons, no feed."), ("peach", "Gentle pop-ups", "Nudges slide down with 'Start' and 'Not now' the same size. Max 3 a day."), ("sky", "Mood-based nudges", "Low mood adds a gratitude prompt. 3 low days bring the support card first.")])}</div>'''
    return page("Stage 2", "Ideate &amp; sketch", "The user flow: <em>one minute</em>, then off the phone",
                "How the screens connect. The evening loop is the core; everything else lives in five bottom tabs.", body, "2 · User flow")

def wf_phone(title, parts, n):
    return f'<div style="text-align:center"><div class="wf"><div class="wfbar"></div>{parts}</div><div class="h3" style="margin-top:12px;font-size:19px">{n}. {title}</div></div>'
def wireframes():
    B = lambda h, t="", cls="": f'<div class="wb {cls}" style="height:{h}px">{t}</div>'
    L = lambda w=80: f'<div class="wl" style="width:{w}%"></div>'
    nav = '<div class="wnav"><i></i><i></i><i></i><i></i><i></i></div>'
    screens = [
        ("Today", L(50) + L(80) + B(110, "Patch + 'Check in' button", "a") + '<div class="wr">' + B(70, "streak") + B(70, "sun") + B(70, "level") + "</div>" + B(70, "screen time ring") + B(54, "tip") + B(54, "gratitude") + nav),
        ("Mood logger", L(40) + L(70) + '<div class="wprog"></div>' + B(150, "Patch face (copies mood)", "a") + L(40) + '<div class="wslider"></div>' + '<div class="wchips">' + "<i></i>" * 8 + "</div>" + B(46, "Next", "btn")),
        ("Screen time", L(40) + L(70) + '<div class="wseg"><i>Synced</i><i>Manual</i></div>' + '<div class="wr">' + '<div class="wring"></div>' + B(110, "over / under goal") + "</div>" + B(90, "hourly bars") + B(110, "by type") + B(46, "Make my plan", "btn")),
        ("AI planner", L(40) + L(70) + B(90, "Why this plan? (reasons)", "a") + '<div class="wtl">' + B(120, "break · time · 3 ideas") + B(70, "focus block") + B(60, "gratitude") + "</div>" + nav),
        ("Break timer", L(70) + '<div class="wcircle">20:00</div>' + B(140, "tick what you did") + B(46, "I'm back", "btn")),
        ("Journal", L(50) + B(70, "prompt + shuffle", "a") + B(120, "lined paper to write") + '<div class="wchips">' + "<i></i>" * 5 + "</div>" + B(46, "Save", "btn") + B(60, "past entries") + nav),
        ("Habits", L(50) + B(100, "Patch + level bar", "a") + B(56, "habit · week dots · tick") + B(56, "habit · week dots · tick") + B(56, "habit") + '<div class="wr">' + B(60, "badge") + B(60, "badge") + B(60, "badge") + "</div>" + nav),
        ("Daily tips", L(70) + B(300, "tip card (swipe)", "a") + '<div class="wdots"></div>' + '<div class="wr">' + B(46, "back", "btn2") + B(46, "next", "btn") + "</div>"),
    ]
    notes = [("1", "Check-in is the biggest thing on Today. Everything else is secondary."), ("2", "The face is the slider's feedback. No numbers shown to the user."), ("3", "Manual entry for phones without sync, as the brief asks."), ("4", "The 'why' sits above the plan, so it never feels random."),
             ("5", "One big timer, not a list of rules."), ("6", "Prompt first, so a blank page isn't scary."), ("7", "Week dots show progress without a number to lose."), ("8", "One tip at a time. Each one says why it works.")]
    css = '''<style>.wf{width:300px;height:600px;margin:0 auto;border:4px solid #2A2342;border-radius:40px;background:#fff;padding:42px 18px 16px;position:relative;display:flex;flex-direction:column;gap:10px;overflow:hidden}
    .wfbar{position:absolute;top:12px;left:50%;width:90px;height:18px;margin-left:-45px;border-radius:12px;background:#2A2342}
    .wb{border:2.5px dashed #9E97B5;border-radius:14px;display:grid;place-items:center;font:700 13px Nunito;color:#655E80;background:#FAF8F4;flex:1;min-height:0;text-align:center;padding:4px}
    .wb.a{background:#EFEBFA;border-style:solid;border-color:#B8ADDF}.wb.btn{flex:none;background:#2A2342;color:#fff;border:0}.wb.btn2{flex:none;border-style:solid}
    .wl{height:12px;border-radius:6px;background:#D9D3E6;flex:none}.wr{display:flex;gap:8px;flex:none}.wr .wb{flex:1}
    .wnav{display:flex;justify-content:space-around;border-top:2.5px solid #D9D3E6;padding-top:10px;flex:none;margin-top:auto}.wnav i{width:26px;height:26px;border-radius:8px;background:#D9D3E6}
    .wprog{height:8px;border-radius:5px;background:linear-gradient(90deg,#9E97B5 50%,#E6E1EF 50%);flex:none}
    .wslider{height:16px;border-radius:9px;border:2.5px solid #9E97B5;flex:none;position:relative}.wslider:after{content:"";position:absolute;left:30%;top:-10px;width:30px;height:30px;border-radius:50%;background:#fff;border:3px solid #2A2342}
    .wchips{display:flex;flex-wrap:wrap;gap:6px;flex:none}.wchips i{width:58px;height:26px;border-radius:14px;border:2.5px solid #B8ADDF}
    .wseg{display:flex;gap:4px;background:#EEEAF4;border-radius:12px;padding:4px;flex:none}.wseg i{flex:1;text-align:center;font:700 12px Nunito;font-style:normal;padding:6px;border-radius:9px;color:#655E80}.wseg i:first-child{background:#fff}
    .wring{width:110px;height:110px;border-radius:50%;border:14px solid #B8ADDF;flex:none}
    .wtl{display:flex;flex-direction:column;gap:10px;flex:1;border-left:3px dotted #B8ADDF;padding-left:12px}
    .wcircle{flex:none;width:200px;height:200px;margin:20px auto;border-radius:50%;border:16px solid #E3DCF7;display:grid;place-items:center;font:700 34px Fredoka}
    .wdots{height:10px;flex:none;background:radial-gradient(circle,#9E97B5 4px,transparent 5px) center/20px 10px repeat-x;width:100px;margin:0 auto}
    .note{display:inline-grid;place-items:center;width:30px;height:30px;border-radius:50%;background:#FFD95E;font:700 15px Fredoka;flex:none}</style>'''
    phones = "".join(wf_phone(t, p, i + 1) for i, (t, p) in enumerate(screens))
    body = css + f'''<div class="grid g4" style="gap:30px 24px">{phones}</div>
    <div class="card" style="margin-top:30px"><div class="grid g4" style="gap:16px 28px">{"".join(f'<div class="row" style="align-items:flex-start;gap:10px"><span class="note">{n}</span><p class="small" style="font-weight:600">{t}</p></div>' for n, t in notes)}</div></div>'''
    return page("Stage 2", "Ideate &amp; sketch", "Low-fi wireframes: <em>8 core screens</em>",
                "Grey boxes first, so the layout and flow get judged before colour. Covers the 6 screens the brief asks for (mood, screen time, AI planner, journal, habits, tips) plus the break timer and Today.", body, "3 · Wireframes")

BOARDS = {"s2-1-scamper": scamper, "s2-2-flow": flow, "s2-3-wireframes": wireframes}
