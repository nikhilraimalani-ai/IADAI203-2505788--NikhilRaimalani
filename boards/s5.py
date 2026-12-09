"""Stage 5 boards: test, reflect, iterate."""
from common import page, patch
ph = lambda f, w=250: f'<img src="img/{f}.png" style="width:{w}px;display:block;filter:drop-shadow(0 14px 20px rgba(42,35,66,.22))">'

def testing():
    M = [("🧭", "Cognitive walkthroughs", "Wharton et al. (1994)", "I walked each persona through 3 tasks (check in and get a plan, take a break, write a good thing), asking at each step: will they know what to do, and will they see it worked?", "lav", "5 issues + 1 AI bug → iteration 1"),
         ("📋", "Heuristic evaluation", "Nielsen (1994)", "Every screen checked against Nielsen's 10 heuristics, each problem rated 0 (none) to 4 (catastrophe).", "mint", "3 issues → iteration 2"),
         ("♿", "Automated accessibility audit", "axe-core 4.10, WCAG 2.2 AA", "A script opens all 13 screens and checks contrast, labels, tap targets (44 px) and text size (12 px+).", "sky", "113 problems → iteration 2"),
         ("🧪", "Engine tests", "18 automated tests", "The AI is tested on its own: the brief's rule, every guardrail, learning, and a scan for guilt words.", "butter", "all pass")]
    methods = "".join(f'<div class="card {c}"><div class="row"><div style="font-size:34px">{e}</div><div><div class="h3">{t}</div><div class="small muted" style="font-weight:700">{s}</div></div></div><p class="small" style="font-weight:600;margin-top:10px">{d}</p><div class="pill" style="margin-top:12px">→ {r}</div></div>' for e, t, s, d, c, r in M)
    F = [("W1", "Iter 1", 3, "Plan", "The 'why' was one long run-on sentence. Hard to read when tired at 9 pm.", "Bullet list, one reason per line, each tagged with its rule"),
         ("W2", "Iter 1", 2, "All long screens", "Content scrolled under the status bar and clashed with the time.", "Soft cream fade behind the status bar"),
         ("W3", "Iter 1", 2, "Habits", "Checking in didn't tick the 'Evening check-in' habit, so you'd do it twice.", "Auto-ticks and adds to the streak"),
         ("W4", "Iter 1", 3, "You", "The helpline card was cramped; the call button competed with the text.", "Stacked card, full-width 'Call 14416'"),
         ("W5", "Iter 1", 1, "Journal", "The calendar colours didn't match the mood history.", "Calendar built from real check-ins"),
         ("A1", "Iter 1", 3, "AI", "Learned the dip came at 9 pm but check-in was 9:40, so learned timing was never used.", "Reminder moves 30 min before the dip"),
         ("H1", "Iter 2", 3, "All", "47 contrast failures: grey labels 4.06:1, orange pills 3.8:1, white on green 3.4:1.", "Darker greys, oranges and green; all 4.5:1+"),
         ("H2", "Iter 2", 2, "Mood, journal, screen", "27 tap targets under 44 px (mood tags 40, colour dots 40, tabs 42).", "Everything 44 px or more"),
         ("H3", "Iter 2", 2, "Nav, badges", "39 bits of text under 12 px.", "12 to 12.5 px minimum"),
         ("H4", "Iter 2", 2, "Plan", "'Not now' couldn't be undone (Nielsen: user control and freedom).", "'Bring it back' and 'Undo' buttons"),
         ("H5", "Iter 2", 2, "Mood", "Arrow keys moved the slider by 0.01, so keyboard users couldn't use it.", "Arrows jump one whole mood"),
         ("H6", "Iter 2", 3, "Tips", "The back button had no name for screen readers (axe: critical).", "Added 'Previous tip' label")]
    sev = {1: "#DDF6EA", 2: "#FFF3C4", 3: "#FFE6D6"}
    rows = "".join(f'<tr><td><span class="tag">{i}</span></td><td style="font-weight:800;white-space:nowrap">{w}</td><td><span class="pill" style="background:{sev[s]}">{s}</span></td><td style="font-weight:700">{sc}</td><td>{p}</td><td style="font-weight:700;color:#167A4E">{f}</td></tr>' for i, w, s, sc, p, f in F)
    table = f'''<table style="width:100%;border-collapse:collapse;font-size:15.5px;line-height:1.35"><tr class="kick" style="text-align:left"><th style="padding:6px">ID</th><th>When</th><th>Sev</th><th>Where</th><th>Problem</th><th>Fix</th></tr>
      {rows}</table><style>td{{padding:9px 8px;border-top:2px solid #F3ECE1;vertical-align:top}}</style>'''
    body = f'''<div class="grid g4" style="gap:22px">{methods}</div>
    <div class="grid" style="grid-template-columns:2.2fr 1fr;gap:26px;margin-top:26px">
      <div class="card"><div class="row" style="justify-content:space-between"><div class="h2">12 findings, all fixed</div><span class="small muted" style="font-weight:700">severity 1 cosmetic · 2 minor · 3 major (Nielsen)</span></div><div style="margin-top:8px">{table}</div></div>
      <div style="display:flex;flex-direction:column;gap:22px">
        <div class="card ink"><div class="kick" style="color:#C9BBFF">Audit results, every screen</div>
          {"".join(f'<div style="margin-top:14px"><div class="row" style="justify-content:space-between"><b>{n}</b><span style="font-family:Fredoka;font-weight:600;font-size:22px">{a} → <span style="color:#9FE2C2">{b}</span></span></div><div style="height:12px;border-radius:9px;background:#3A3352;margin-top:6px;overflow:hidden"><div style="width:{a / 47 * 100:.0f}%;height:100%;background:#FF9E7D"></div></div></div>' for n, a, b in [("Accessibility errors", 47, 0), ("Tap targets < 44 px", 27, 0), ("Text < 12 px", 39, 0)])}
          <p class="small" style="color:#E9E2FF;margin-top:14px">v1.0 → v1.2. Re-run with tools/audit.py.</p></div>
        <div class="card peach"><div class="kick" style="color:#A33B0C">Honest limit</div><p class="small" style="font-weight:600;margin-top:8px">I didn't have 2 to 3 real testers, so these are expert methods, not user tests. They catch usability and access problems well, but not how real students <i>feel</i>. The test script and feedback form (10-question SUS + 5 task questions) are in <b>testing/</b>, ready for real users.</p></div></div></div>'''
    return page("Stage 5", "Test &amp; iterate", "How I tested it, and <em>what broke</em>",
                "Three kinds of testing on the working prototype. Every finding has an ID, a severity and a fix, and both older versions can still be opened (?v=1.0, ?v=1.1).", body, "1 · Testing and findings")

def pair(a, b, wa="v1.0", wb="v1.1", w=250):
    return f'<div class="row" style="gap:18px;align-items:center;justify-content:center"><div style="text-align:center"><span class="pill" style="background:#FFE6D6;margin-bottom:10px">{wa} before</span>{ph(a, w)}</div><div style="font:700 40px Fredoka;color:#6C4CF1">→</div><div style="text-align:center"><span class="pill" style="background:#DDF6EA;margin-bottom:10px">{wb} after</span>{ph(b, w)}</div></div>'

def iter1():
    C = [("W1", "The 'why' became a list", "plan-v1.0", "plan-v1.1", "A tired student skims. One reason per line, each tagged (R1, L2…) so it links to the rules."),
         ("W3", "Check-in ticks the habit", "habits-v1.0", "habits-v1.1", "Before: checked in, but the habit still said not done. After: ticked, streak 7."),
         ("W4", "A clearer helpline card", "you-v1.0", "you-v1.1", "For Zoya, the support card has to be the easiest thing to use. Now a full-width button.")]
    cards = "".join(f'<div class="card" style="padding:22px"><div class="row"><span class="tag">{i}</span><div class="h3">{t}</div></div><div style="margin-top:16px">{pair(a, b, w=200)}</div><p class="small" style="font-weight:600;margin-top:14px">{d}</p></div>' for i, t, a, b, d in C)
    body = f'''<div class="grid g3" style="gap:24px">{cards}</div>
    <div class="grid" style="grid-template-columns:1fr 1.3fr;gap:24px;margin-top:24px;align-items:start">
      <div class="card"><div class="row"><span class="tag">W2</span><div class="h3">No more text under the clock</div></div><div style="margin-top:14px">{pair("plan-scroll-v1.0", "plan-scroll-v1.1", w=200)}</div></div>
      <div class="card lav"><div class="row"><span class="tag" style="background:#fff">A1</span><div class="h3">The AI fix: plan before the dip, not after</div></div>
        <div class="grid g2" style="gap:16px;margin-top:16px"><div class="card" style="box-shadow:none"><div class="kick" style="color:#A33B0C">Before</div><p style="font-weight:700;margin-top:6px">Dip ≈ 9:00 pm<br>Check-in ≈ 9:40 pm<br>Break ≈ 9:55 pm</p><p class="small muted" style="font-weight:600;margin-top:6px">The engine knew when she dipped but couldn't act, because the plan arrived after.</p></div>
        <div class="card" style="box-shadow:none"><div class="kick" style="color:#167A4E">After</div><p style="font-weight:700;margin-top:6px">Dip ≈ 9:00 pm<br>Reminder 8:30 pm<br>Break ≈ 8:50 pm</p><p class="small muted" style="font-weight:600;margin-top:6px">L3 now moves the reminder 30 min before the learned dip. Test 13 checks it.</p></div></div>
        <p class="small" style="font-weight:600;margin-top:14px">Found by running the 21-day simulation and seeing every learned break time land after the dip. A good example of testing the logic, not just the screens.</p></div></div>'''
    return page("Stage 5", "Test &amp; iterate", "Iteration 1: fixes from <em>the walkthroughs</em>",
                "v1.0 → v1.1. Real screenshots of both versions from the same prototype (open them with ?v=1.0 and ?v=1.1).", body, "2 · Iteration 1")

def iter2():
    C = [("H1 H2", "Bigger tags, darker text", "mood-v1.1", "mood-v1.2", "Mood tags 40 → 44 px tall. Grey labels from 4.06:1 to 5.75:1 contrast."),
         ("H4", "Undo for 'Not now'", "plan-skipped-v1.1", "plan-skipped-v1.2", "Skipping was final. Now 'Bring it back' restores the item, as Nielsen's 'user control' heuristic asks."),
         ("H1 H2", "Clearer screen-time screen", "screen-v1.1", "screen-v1.2", "Tabs 42 → 46 px. The '1h 50m over goal' pill from 3.8:1 to 5.5:1."),
         ("H2", "Journal colour dots", "journal-v1.1", "journal-v1.2", "Colour dots and the prompt shuffle from 40 → 44 px, so they're easy to hit with a thumb.")]
    cards = "".join(f'<div class="card" style="padding:20px"><div class="row"><span class="tag">{i}</span><div class="h3" style="font-size:20px">{t}</div></div><div style="margin-top:14px">{pair(a, b, "v1.1", "v1.2", w=150)}</div><p class="small" style="font-weight:600;margin-top:12px">{d}</p></div>' for i, t, a, b, d in C)
    body = f'''<div class="grid g4" style="gap:18px;grid-template-columns:repeat(4,minmax(0,1fr))">{cards}</div>
    <div class="card ink" style="margin-top:24px;display:grid;grid-template-columns:auto 1fr 1fr 1fr;gap:30px;align-items:center">{patch(5, 110, level=3)}
      {"".join(f'<div><div style="font:700 50px Fredoka;color:#FFD95E;line-height:1">{a}</div><p style="color:#E9E2FF;font-weight:700;margin-top:6px">{b}</p></div>' for a, b in [("47 → 0", "accessibility errors (axe-core, WCAG 2.2 AA)"), ("27 → 0", "tap targets under 44 px"), ("39 → 0", "pieces of text under 12 px")])}</div>
    <div class="card" style="margin-top:24px"><div class="h3">What I learned</div><p style="font-weight:600;margin-top:8px">The pastel look I liked in Stage 1 was the thing failing the audit: soft greys on cream look calm but are hard to read. Darkening them by one step kept the feel and fixed it. I also learned to test the AI with a simulation, not just by looking at screens. The biggest bug (A1) didn't show on any screen.</p></div>'''
    return page("Stage 5", "Test &amp; iterate", "Iteration 2: fixes from <em>the audit</em>",
                "v1.1 → v1.2, driven by the heuristic review and the automated accessibility audit. Same prototype, real screenshots.", body, "3 · Iteration 2")

def ethics():
    E = [("🔒", "Privacy", "lav", ["Mood, journal and patterns stay on the phone", "Never reads messages or what you watch, only totals by app type", "Weekly summary sharing is off by default", "'Reset what Patch learned' in one tap"]),
         ("💛", "Wellbeing over engagement", "peach", ["About a minute a day in the app; success is less phone time, including less MindPatch", "Max 3 nudges a day, quiet hours from 11 pm", "No feed, nothing to scroll", "Not therapy: Tele MANAS 14416 is always one tap away"]),
         ("🚫", "No dark patterns", "rose", ["Streaks nap, they never reset", "Sunshine only goes up", "No guilt words (checked by test 18)", "'Not now' is the same size as 'Start'", "Core features free"]),
         ("⚖️", "Fair and inclusive", "mint", ["Manual entry for phones without sync", "Gaming counted as social time, not judged (Kabir)", "Plain words, no clinical labels", "WCAG 2.2 AA, 44 px targets, mood never shown by colour alone"]),
         ("🤖", "Honest AI", "sky", ["Rules you can read, not a black box", "Every plan says why", "Learning needs 5 days and can't remove the support card (G6)", "Simulated data is always labelled as simulated"]),
         ("🌱", "Sustainable", "butter", ["Runs on the phone: no servers, no data centre energy for each check-in", "The whole app, fonts included, is about 250 KB", "No internet needed once it has loaded", "Encourages real-world breaks: walks, water, sleep"])]
    cards = "".join(f'<div class="card {c}"><div class="row"><div style="font-size:36px">{e}</div><div class="h2" style="font-size:27px">{t}</div></div><ul class="clean" style="margin-top:14px">{"".join(f"<li style=font-size:17px;font-weight:600>{x}</li>" for x in L)}</ul></div>' for e, t, c, L in E)
    risks = [("Could the app make an anxious student check it more?", "Possible. That's why there's no feed, max 3 nudges and no streak loss. Real testing should watch for this."),
             ("What if the AI learns something wrong?", "Guardrails cap what it can do, every item can be skipped, and learning can be reset."),
             ("Is it okay to show a helpline in a student app?", "Yes, but only after 3 low check-ins and worded gently. It never says 'you are depressed'.")]
    body = f'''<div class="grid g3" style="gap:24px">{cards}</div>
    <div class="card" style="margin-top:24px"><div class="h2">Questions I'm still not fully sure about</div><div class="grid g3" style="gap:22px;margin-top:12px">{"".join(f'<div><p style="font-weight:800">{q}</p><p class="small" style="font-weight:600;margin-top:6px;color:var(--ink2)">{a}</p></div>' for q, a in risks)}</div></div>'''
    return page("Stage 5", "Test &amp; iterate", "Ethics: an app that wants you <em>off your phone</em>",
                "A wellness app can easily become one more thing pulling at students. These are the rules MindPatch is built on, and the open questions.", body, "4 · Ethics and sustainability")

BOARDS = {"s5-1-testing": testing, "s5-2-iteration1": iter1, "s5-3-iteration2": iter2, "s5-4-ethics": ethics}
