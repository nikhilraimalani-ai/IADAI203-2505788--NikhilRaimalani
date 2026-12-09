"""Stage 3 boards: the hi-fi prototype."""
from common import page, patch
ph = lambda f, w=300: f'<img src="img/{f}.png" style="width:{w}px;display:block;filter:drop-shadow(0 18px 24px rgba(42,35,66,.25))">'

def screens():
    F = [("1", "Mood logging", "05-mood-set", "lav", "Drag the slider and Patch's face and colour change with you. Words, not numbers. Optional tags."),
         ("2", "Screen-time dashboard", "07-screen-sync", "sky", "Synced from Digital Wellbeing, or entered by hand. Goal ring, hourly bars, by type. No shame."),
         ("3", "AI detox planner", "10-plan", "mint", "Max 3 items, each with a time, 3 ideas and a 'Not now'. The 'why' lists the exact rules that fired."),
         ("4", "Gratitude journal", "17-journal-writing", "peach", "A prompt, lined paper, a mood colour and a sticker. Private, with a 2-week colour calendar."),
         ("5", "Habits with rewards", "19-habits", "butter", "Week dots, streaks that nap, badges, goals per week. Sunshine grows Patch through 5 levels.")]
    top = "".join(f'<div style="display:flex;flex-direction:column;align-items:center;gap:14px"><div class="row" style="gap:10px"><span style="width:40px;height:40px;border-radius:12px;background:var(--ink);color:#fff;display:grid;place-items:center;font:700 22px Fredoka">{n}</span><div class="h3">{t}</div></div>{ph(f, 300)}<div class="card {c}" style="padding:14px 16px;box-shadow:none"><p class="small" style="font-weight:600">{d}</p></div></div>' for n, t, f, c, d in F)
    S = [("03-lock", "Notifications"), ("30-home-before", "Today"), ("14-break-ticked", "Break timer"), ("15-reward", "Reward"), ("25-tips", "Daily tips"), ("27-learn", "AI learning"), ("29-you", "Settings and help")]
    bottom = "".join(f'<div style="text-align:center">{ph(f, 205)}<div class="small" style="font-weight:800;margin-top:10px">{t}</div></div>' for f, t in S)
    body = f'''<div class="grid g5" style="gap:26px;align-items:start">{top}</div>
    <div class="card" style="margin-top:34px;padding:26px 30px"><div class="row" style="justify-content:space-between"><div class="h2">Plus the screens that tie it together</div><span class="pill" style="background:var(--mint)">13 screens · 0 accessibility errors (axe-core)</span></div>
    <div style="display:flex;justify-content:space-between;margin-top:20px">{bottom}</div></div>'''
    return page("Stage 3", "Prototype", "All five features, <em>working</em>",
                "Built as a real web app, not linked pictures: the slider moves, the planner runs the AI, the timer counts, the journal saves. Also imported into Canva as a 20-slide clickable prototype.", body, "1 · Hi-fi screens")

def interactions():
    faces = "".join(f'<div style="text-align:center">{patch(m, 100)}<div class="small" style="font-weight:800">{w}</div></div>' for m, w in [(1, "1"), (1.8, "1.8"), (2.6, "2.6"), (3.4, "3.4"), (4.2, "4.2"), (5, "5")])
    body = f'''<div class="grid" style="grid-template-columns:1.25fr 1fr 1fr;gap:28px">
      <div class="card lav"><div class="kick" style="color:#5136C9">Animated mood slider</div><div class="h2" style="margin-top:6px">Patch copies your face as you drag</div>
        <div class="row" style="justify-content:space-between;margin-top:18px">{faces}</div>
        <div style="height:20px;border-radius:99px;margin-top:14px;background:linear-gradient(90deg,#8FA5F5,#B39CFF,#FFD36B,#7FDDB0,#FF9E7D)"></div>
        <div class="row" style="justify-content:center;gap:22px;margin-top:18px">{ph("04-mood-empty", 190)}{ph("05-mood-set", 190)}{ph("06-mood-great", 190)}</div><p class="small" style="font-weight:600;margin-top:16px">Eyes, brows, mouth, cheeks and the sprout all move smoothly; the colour snaps to the nearest mood so it never looks muddy. Patch bobs and blinks the whole time. Arrow keys jump one whole step (added in iteration 2).</p></div>
      <div class="card" style="display:flex;flex-direction:column;align-items:center;gap:14px"><div class="kick" style="align-self:flex-start">Simulated notifications</div>{ph("31-banner", 250)}<p class="small" style="font-weight:600">"5-minute breathing break?" slides down with Start and Not now. The engine decides if it may be sent: not in quiet hours, not in a study block, max 3 a day.</p></div>
      <div class="card" style="display:flex;flex-direction:column;align-items:center;gap:14px"><div class="kick" style="align-self:flex-start">Break and reward</div>{ph("15-reward", 250)}<p class="small" style="font-weight:600">The breathing circle grows over 4 s and shrinks over 4 s, with "Breathe in… out" cues. Finishing gives sunshine, confetti and a level bar. Missing a break takes nothing away.</p></div></div>
    <div class="grid g4" style="gap:24px;margin-top:28px">{"".join(f'<div class="card {c}"><div style="font-size:34px">{e}</div><div class="h3" style="margin-top:8px">{h}</div><p class="small" style="font-weight:600;margin-top:6px">{t}</p></div>' for c, e, h, t in [
        ("mint", "🫧", "Journal pop-ups", "Saving shows a soft toast: 'Saved. Only you can see this. +10 ☀️'. Bottom sheets slide up for new habits."),
        ("peach", "🎨", "Colour psychology", "Calm lavender and blue for planning, warm peach for gratitude, mint for growth. No warning red anywhere."),
        ("sky", "♿", "Accessible", "4.5:1 contrast, 44 px targets, labels on every icon button, mood shown by face + word + colour, reduce-motion respected."),
        ("butter", "🔁", "Coherent", "Same cards, buttons, Patch and bottom tabs on every screen. Today links to the plan, journal, tips and screen time.")])}</div>'''
    return page("Stage 3", "Prototype", "Interactions that <em>feel alive</em>",
                "The brief asks for animated sliders, journaling pop-ups, AI nudges and notification flows. These are all live in the prototype.", body, "2 · Interactions")

BOARDS = {"s3-1-screens": screens, "s3-2-interactions": interactions}
