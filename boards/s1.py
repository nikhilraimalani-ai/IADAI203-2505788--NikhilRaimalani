"""Stage 1 boards: Empathise and define."""
from common import page, patch

def research():
    stats = [
        ("lav", "11%", "of 11 to 15 year olds showed problematic social media use in 2022, up from 7% in 2018. Girls 13%, boys 9%.", "WHO Europe, HBSC study, 280,000 young people in 44 countries (2024)", "tilt-l"),
        ("peach", "81%", "of Indian school students said studies, exams and results make them anxious.", "NCERT Manodarpan survey of 3.79 lakh students (2022)", "tilt-r"),
        ("mint", "237", "notifications a day for half of the 11 to 17 year olds tracked. The median student picked up the phone 51 times.", "Common Sense Media, phone tracking of 203 students (2023)", ""),
        ("sky", "47 s", "is how long people now stay on one screen before switching. About half of switches are self-interruptions.", "Mark, Attention Span (2023)", "tilt-l"),
        ("butter", "65%", "of 15 year olds across the OECD said devices distracted them in at least some maths lessons.", "OECD, PISA 2022 (2023)", "tilt-r"),
        ("rose", "3.9%", "of people who install a mental health app are still using it after 15 days.", "Baumel et al. (2019), JMIR", ""),
    ]
    cards = "".join(f'<div class="card {c} {t}"><div class="tape"></div><div class="big">{n}</div><p class="mt" style="margin-top:12px;font-weight:600">{d}</p><div class="src">{s}</div></div>' for c, n, d, s, t in stats)
    counter = [
        ("Screens aren't simply bad", "In 120,000 English teens, moderate use went with slightly <b>better</b> wellbeing. Trouble only started past a point.", "Przybylski &amp; Weinstein (2017)"),
        ("The effect is small", "Time online explains under 0.5% of the difference in teen mental health. Self-reported screen time is often wrong.", "Odgers &amp; Jensen (2020)"),
        ("When matters more than how long", "Phone use around bedtime hurts sleep more than total daily use.", "Dibben et al. (2023)"),
    ]
    works = [
        ("Small limits", "10 min per social app a day for 3 weeks: less loneliness and low mood.", "Hunt et al. (2018), RCT, 143 students"),
        ("Short breaks", "One week off social media: better wellbeing, less anxiety.", "Lambert et al. (2022), RCT, 154 adults"),
        ("A pause with a way out", "A few seconds of friction before an app opens, plus an easy 'continue', cut app openings. A message on its own did nothing.", "Grüning et al. (2023), PNAS"),
        ("Guided calm", "10 to 20 minutes of guided meditation a day lowered stress in medical students.", "Yang et al. (2018), RCT"),
    ]
    body = f'''<div class="grid g3" style="gap:28px">{cards}</div>
    <div class="grid" style="grid-template-columns:1.05fr 1.4fr;gap:28px;margin-top:34px">
      <div class="card ink"><div class="kick" style="color:#C9BBFF">The twist</div><div class="h2" style="margin-top:8px">It's not the hours, it's the moments</div>
        <div style="display:flex;flex-direction:column;gap:14px;margin-top:16px">{"".join(f'<div><div class="h3" style="font-size:20px;color:#FFD95E">{h}</div><p style="font-size:16.5px;color:#E9E2FF">{t}</p><div class="src" style="color:#A89FC4">{s}</div></div>' for h, t, s in counter)}</div></div>
      <div class="card"><div class="kick">What actually helps (tested, not guessed)</div>
        <div class="grid g2" style="margin-top:14px;gap:16px">{"".join(f'<div class="card mint" style="padding:18px 20px;box-shadow:none"><div class="h3" style="font-size:20px">{h}</div><p class="small" style="margin-top:6px">{t}</p><div class="src">{s}</div></div>' for h, t, s in works)}</div>
        <div class="so"><b>So MindPatch:</b> targets the risky moments (stress, study, bedtime), suggests small breaks with a real action, adds a pause with an easy way out, and never chases a "perfect" number of hours.</div></div>
    </div>'''
    return page("Stage 1", "Empathise &amp; define", "What the research <em>actually says</em>",
                "Secondary research from WHO, OECD, NCERT and peer-reviewed studies. I checked every number against the original source.", body, "1 · Research")

PERSONAS = [
    dict(n="Aanya", a=17, who="Class 12, boards + JEE coaching · Ahmedabad", type="The stress scroller", c="lav", col="#6C4CF1", mood=2.2,
         q="I open Instagram to check one message and it's 40 minutes later and I feel worse.",
         st="5h 50m", peak="9 to 11 pm", apps="Instagram, YouTube Shorts", tried="Deleting Instagram (lasted 2 days)",
         says="Just one more reel. I'm so behind.", thinks="Everyone else is coping better.", does="Picks up the phone every 10 to 15 min while studying, scrolls in bed.", feels="Guilty, tired, anxious about mocks.",
         need="Catch the stress moment, offer a real break, protect sleep."),
    dict(n="Kabir", a=19, who="First-year B.Tech, hostel · Pune", type="The night gamer", c="mint", col="#167A4E", mood=3.4,
         q="Gaming is how I talk to my friends. I don't want to quit, I just want to stop being exhausted.",
         st="7h, 3h of it gaming", peak="11 pm to 2 am", apps="Valorant, Discord", tried="Habit apps (quit after breaking a streak)",
         says="One more match, then sleep.", thinks="I'm in control. I just need more sleep.", does="Plays till 2 am, snoozes alarms, skips breakfast.", feels="Happy with friends, defensive about screen time.",
         need="Respect gaming as social time, agree a cut-off, never guilt-trip."),
    dict(n="Zoya", a=15, who="Class 10, board year · Surat", type="The anxious checker", c="peach", col="#A33B0C", mood=1.5,
         q="If I don't reply quickly I feel like I'm missing something. Then I can't focus on maths.",
         st="4h 30m but 110 pick-ups", peak="All day, in bursts", apps="WhatsApp, Snapchat streaks", tried="Parents' phone rules (end in fights)",
         says="One sec, I need to reply.", thinks="If I miss something I'll be left out.", does="Checks every few minutes, keeps Snap streaks alive.", feels="Jumpy, scared of missing out, pressured.",
         need="Calm the checking urge, keep it private, help her settle before study."),
]
def personas():
    def one(p):
        return f'''<div class="card" style="padding:0;overflow:hidden">
        <div class="{p["c"]}" style="padding:24px 26px;display:flex;gap:18px;align-items:center;border-bottom:2px solid #F1E8DA">
          <div style="flex:none">{patch(p["mood"], 96)}</div>
          <div><div class="kick" style="color:{p["col"]}">{p["type"]}</div><div class="h2" style="font-size:36px">{p["n"]}, {p["a"]}</div><div class="small muted" style="font-weight:700">{p["who"]}</div></div></div>
        <div style="padding:20px 26px 24px">
          <p style="font-size:19px;font-weight:700;font-style:italic">"{p["q"]}"</p>
          <div class="grid g2" style="gap:10px 18px;margin-top:16px">{"".join(f'<div><div class="kick" style="font-size:12px">{k}</div><div style="font-weight:700;font-size:16px">{v}</div></div>' for k, v in [("Screen time", p["st"]), ("Worst time", p["peak"]), ("Main apps", p["apps"]), ("Tried before", p["tried"])])}</div>
          <div class="grid g2" style="gap:10px;margin-top:18px">{"".join(f'<div style="background:{bg};border-radius:16px;padding:12px 14px"><div class="kick" style="font-size:12px;color:{fc}">{k}</div><div class="small" style="font-weight:600;margin-top:3px">{v}</div></div>' for k, v, bg, fc in [("Says", p["says"], "#F3EFFF", "#5136C9"), ("Thinks", p["thinks"], "#E8F4FF", "#2F6DBF"), ("Does", p["does"], "#E6F7EF", "#167A4E"), ("Feels", p["feels"], "#FFEFE6", "#A33B0C")])}</div>
          <div class="so"><b>MindPatch must:</b> {p["need"]}</div></div></div>'''
    body = f'<div class="grid g3" style="gap:28px">{"".join(one(p) for p in PERSONAS)}</div>'
    return page("Stage 1", "Empathise &amp; define", "Three students, <em>three reasons</em> they reach for the phone",
                "Composite personas built from the research and from public user voices (Common Sense Media teen panel, app store reviews). Patch shows how each of them usually feels by 9 pm. They are not real people.", body, "2 · Personas and empathy maps")

def journey():
    steps = [("6:00 pm", "Starts studying", 3.4, "Phone face-up on the desk", "Pings break focus every few minutes"),
             ("7:30 pm", "Hits a hard question", 2.6, "Opens Instagram 'for a minute'", "Stress is the trigger, not boredom"),
             ("8:15 pm", "Still scrolling", 2.1, "40 minutes gone, guilt kicks in", "Nothing interrupts the loop"),
             ("9:00 pm", "Energy dip", 1.8, "Low mood, behind on work", "Needs a real break, not a lecture"),
             ("11:00 pm", "Bed, phone in hand", 2.0, "Reels until 12:40 am", "Bedtime use hurts sleep most"),
             ("7:00 am", "Tired morning", 2.3, "Snoozes, skips breakfast", "Cycle starts again")]
    W, H = 1720, 230
    Y = lambda m: 30 + (3.6 - m) / 2.0 * (H - 60)
    pts = [(80 + i * (W - 160) / 5, Y(m)) for i, (_, _, m, _, _) in enumerate(steps)]
    path = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts)
    curve = f'''<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}">
      <line x1="20" y1="{Y(3):.0f}" x2="{W - 20}" y2="{Y(3):.0f}" stroke="#D9CEF9" stroke-width="3" stroke-dasharray="10 10"/>
      <text x="{W - 20}" y="{Y(3) - 10:.0f}" text-anchor="end" font-family="Nunito" font-weight="800" font-size="15" fill="#655E80">mood "okay"</text>
      <path d="{path}" fill="none" stroke="#6C4CF1" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/>
      {"".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="15" fill="{["#8FA5F5","#B39CFF","#FFD36B","#7FDDB0","#FF9E7D"][round(m)-1]}" stroke="#2A2342" stroke-width="4"/>' for (x, y), (_, _, m, _, _) in zip(pts, steps))}</svg>'''
    cols = "".join(f'<div><div class="tag">{t}</div><div class="h3" style="margin-top:8px;font-size:21px">{h}</div><p class="small" style="margin-top:6px;font-weight:600">{d}</p><p class="small" style="margin-top:8px;color:#A33B0C;font-weight:700">↳ {pain}</p></div>' for t, h, m, d, pain in steps)
    hmw = ["How might we notice the stress moment <b>before</b> the scroll starts?", "How might we make a break feel <b>easier than</b> one more reel?",
           "How might we protect sleep <b>without</b> parents' rules or guilt?", "How might we keep students coming back <b>without</b> making them hooked on us?"]
    body = f'''<div class="card" style="padding:28px 30px">
      <div class="row" style="justify-content:space-between"><div class="h2">Aanya's Tuesday evening</div><span class="pill" style="background:var(--lav)">emotion curve</span></div>
      <div style="margin-top:8px">{curve}</div>
      <div class="grid" style="grid-template-columns:repeat(6,1fr);gap:20px;margin-top:4px">{cols}</div></div>
    <div class="grid" style="grid-template-columns:1.1fr 1fr;gap:28px;margin-top:28px">
      <div class="card ink" style="display:flex;gap:26px;align-items:center"><div style="flex:none">{patch(2.4, 150)}</div><div><div class="kick" style="color:#C9BBFF">Problem statement</div>
        <p style="font-size:24px;line-height:1.4;font-weight:700;margin-top:10px">Students like Aanya don't need to quit their phones. They need help at the <span style="color:#FFD95E">exact moments</span> stress turns into scrolling and scrolling eats into sleep, in a way that feels kind, private and quick.</p></div></div>
      <div class="card butter"><div class="kick" style="color:#7E5600">How might we…</div><ul class="clean" style="margin-top:12px">{"".join(f'<li style="font-size:19px;font-weight:600">{h}</li>' for h in hmw)}</ul></div></div>'''
    return page("Stage 1", "Empathise &amp; define", "Where the evening <em>goes wrong</em>",
                "A journey map of the stress scroller's evening, built from the persona and the research. The dips show where MindPatch should step in.", body, "3 · Journey map and problem")

def apps():
    A = [("Headspace", "🧘", "lav", "Calm, friendly voice. Short guided sessions that actually lower stress.", "Most content behind a paywall. Doesn't touch phone habits at all.", "Short guided breaks, warm tone"),
         ("Forest", "🌳", "mint", "A tree that grows while you stay off the phone. Simple and visual.", "Leaving kills the tree, which feels like punishment. Coins come slowly.", "A growing character, but no punishment"),
         ("Reflectly", "📓", "peach", "Easy daily journaling with prompts. 'Feels like someone checks in'.", "Prompts repeat. Pushy upgrade screens.", "Prompted gratitude, kept fresh"),
         ("one sec", "⏸️", "sky", "A short pause before a chosen app opens. Tested in a PNAS study.", "Only friction. No help with stress or sleep.", "Pause with an easy way out"),
         ("Finch", "🐣", "butter", "A pet that grows with self-care. Playful, warm, loved by teens.", "Lots of features can feel busy. Streak anxiety for some.", "Mascot + gentle streaks that don't break")]
    cards = "".join(f'''<div class="card" style="padding:22px"><div class="row"><div style="width:58px;height:58px;border-radius:18px;display:grid;place-items:center;font-size:30px" class="{c}">{e}</div><div class="h2" style="font-size:27px">{n}</div></div>
      <div style="margin-top:16px"><div class="kick" style="color:#167A4E">Works</div><p class="small" style="font-weight:600;margin-top:3px">{w}</p></div>
      <div style="margin-top:12px"><div class="kick" style="color:#A33B0C">Doesn't</div><p class="small" style="font-weight:600;margin-top:3px">{b}</p></div>
      <div class="so" style="font-size:15.5px"><b>Take:</b> {t}</div></div>''' for n, e, c, w, b, t in A)
    gap = [("Mood", "✅", "—", "✅", "—", "✅"), ("Screen time", "—", "partly", "—", "✅", "—"), ("Plan that adapts to you", "—", "—", "—", "—", "—"), ("Journal", "—", "—", "✅", "—", "✅"), ("Habits + rewards", "partly", "✅", "—", "—", "✅"), ("Free core features", "—", "partly", "—", "partly", "✅")]
    table = f'''<table style="width:100%;border-collapse:separate;border-spacing:0 6px;font-size:17px"><tr style="text-align:left"><th></th>{"".join(f'<th class="kick" style="padding:0 10px">{h}</th>' for h in ["Headspace", "Forest", "Reflectly", "one sec", "Finch", "MindPatch"])}</tr>
      {"".join(f'<tr style="background:#fff"><td style="padding:10px 14px;font-weight:800;border-radius:12px 0 0 12px">{r[0]}</td>{"".join(f"<td style=padding:10px;font-weight:700>{v}</td>" for v in r[1:])}<td style="padding:10px;font-weight:800;color:#167A4E;border-radius:0 12px 12px 0">✅</td></tr>' for r in gap)}</table>'''
    body = f'''<div class="grid g5" style="gap:22px">{cards}</div>
    <div class="grid" style="grid-template-columns:1.6fr 1fr;gap:28px;margin-top:28px"><div class="card"><div class="h2">The gap</div><p class="muted small" style="margin-top:4px">No app I looked at links how you feel to how you use your phone and then plans around it.</p><div style="margin-top:8px">{table}</div></div>
    <div class="card lav" style="display:flex;flex-direction:column;justify-content:center;gap:12px"><div style="text-align:center">{patch(4.6, 140, level=3)}</div><div class="h2" style="text-align:center">MindPatch's spot</div><p style="text-align:center;font-weight:600">Mood + screen time in, a small kind plan out. A mascot that grows, streaks that nap instead of breaking, and nothing important behind a paywall.</p></div></div>'''
    return page("Stage 1", "Empathise &amp; define", "What other apps <em>get right</em> and wrong",
                "Based on each app's store listing, published user reviews and, for one sec, the PNAS study. Ticks show the core free features as listed; apps change, so treat them as a snapshot.", body, "4 · App review")

def behaviour():
    body = f'''<div class="grid g3" style="gap:28px">
     <div class="card lav"><div class="kick" style="color:#5136C9">Habit loop (Eyal's Hook model, flipped)</div><div class="h2" style="margin-top:8px">Use the hook for good</div>
       <svg viewBox="0 0 420 300" width="100%" style="margin-top:10px">{"".join(f'<g><circle cx="{x}" cy="{y}" r="58" fill="#fff" stroke="#6C4CF1" stroke-width="4"/><text x="{x}" y="{y - 6}" text-anchor="middle" font-family="Fredoka" font-weight="600" font-size="19" fill="#2A2342">{a}</text><text x="{x}" y="{y + 18}" text-anchor="middle" font-family="Nunito" font-weight="700" font-size="13" fill="#5B5475">{b}</text></g>' for x, y, a, b in [(110, 70, "Trigger", "9 pm check-in"), (310, 70, "Action", "2 taps"), (310, 230, "Reward", "Patch grows"), (110, 230, "Investment", "it learns you")])}
       {"".join(f'<path d="{d}" stroke="#6C4CF1" stroke-width="4" marker-end="url(#ar)" fill="none"/>' for d in ["M172 70 H240", "M310 132 V164", "M248 230 H180", "M110 168 V136"])}<defs><marker id="ar" viewBox="0 0 10 10" refX="6" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#6C4CF1"/></marker></defs></svg>
       <p class="small" style="font-weight:600">Social apps use variable rewards to keep you scrolling. MindPatch uses a steady, predictable reward instead, so there's nothing to chase.</p></div>
     <div class="card mint"><div class="kick" style="color:#167A4E">Fogg behaviour model</div><div class="h2" style="margin-top:8px">B = Motivation × Ability × Prompt</div>
       <ul class="clean" style="margin-top:16px"><li><b>Ability up:</b> check-in takes 2 taps, about 10 seconds</li><li><b>Prompt at the right time:</b> the reminder learns when your dip comes</li><li><b>Motivation:</b> Patch reacts and grows, and the "why" makes the plan feel fair</li><li><b>Tiny steps:</b> breaks are 10 to 20 min with 3 easy ideas</li></ul>
       <div class="so"><b>Habits take time:</b> about 66 days on average, but a missed day doesn't undo progress (Lally et al., 2010). So streaks pause, they never reset.</div></div>
     <div class="card peach"><div class="kick" style="color:#A33B0C">Nudges (Thaler &amp; Sunstein)</div><div class="h2" style="margin-top:8px">Nudge, never shove</div>
       <ul class="clean" style="margin-top:16px"><li><b>Default:</b> quiet hours on from 11 pm</li><li><b>Friction:</b> a 5-second pause before social apps, always skippable (Grüning et al., 2023)</li><li><b>Salience:</b> the break shows up just before your usual dip</li><li><b>Feedback:</b> a weekly mood vs screen pattern, because just tracking helped in Hunt et al. (2018)</li><li><b>Positive reinforcement:</b> sunshine for doing, nothing taken away for not doing</li></ul></div></div>
    <div class="card ink" style="margin-top:28px;display:flex;gap:30px;align-items:center"><div style="flex:none">{patch(4.4, 120, gear=["glasses"])}</div>
      <div class="grid g4" style="gap:24px;flex:1">{"".join(f'<div><div class="h3" style="color:#FFD95E;font-size:21px">{h}</div><p class="small" style="color:#E9E2FF;margin-top:6px">{t}</p></div>' for h, t in [("No dark patterns", "No fake urgency, no shame copy, no infinite feed inside MindPatch."), ("Always a way out", "Every nudge has 'Not now', the same size as the main button."), ("Gratitude works", "Writing down good things lifted wellbeing in Emmons &amp; McCullough (2003)."), ("Small wins", "Rewards in minutes, not hours. Forest users complained the big tree was out of reach.")])}</div></div>'''
    return page("Stage 1", "Empathise &amp; define", "Behaviour science, <em>used kindly</em>",
                "How nudging, habit loops and positive reinforcement shape the design, and the lines MindPatch won't cross.", body, "5 · Behaviour change")

def moodboard():
    sw = [("#6C4CF1", "Purple", "Main actions. Calm but confident."), ("#E9E2FF", "Lavender", "Brief asks for calm hues. Plan cards."), ("#DDF0FF", "Pastel blue", "Focus and screen time."), ("#DDF6EA", "Mint", "Growth, done, 'why this plan'."), ("#FFE6D6", "Peach", "Warmth, gratitude, journal."), ("#FFF3C4", "Butter", "Tips and rewards."), ("#FFF8EE", "Cream", "Background, softer than white at night."), ("#2A2342", "Ink", "Text. Plum, not black.")]
    moods = [(1, "Really low"), (2, "A bit low"), (3, "Okay"), (4, "Good"), (5, "Great")]
    body = f'''<div class="grid" style="grid-template-columns:1.25fr 1fr;gap:28px">
      <div class="card"><div class="kick">Colour</div><div class="grid g4" style="gap:16px;margin-top:14px">{"".join(f'<div><div style="height:96px;border-radius:20px;background:{c};border:2px solid #EADFCF"></div><div class="h3" style="font-size:19px;margin-top:8px">{n}</div><div class="small muted" style="font-weight:600">{c}<br>{d}</div></div>' for c, n, d in sw)}</div>
      <div class="so"><b>Colour psychology:</b> soft lavender and blue read as calm; warm peach and butter stop it feeling clinical. No warning red anywhere, because MindPatch never scolds.</div></div>
      <div class="card lav"><div class="kick" style="color:#5136C9">Meet Patch</div><div class="row" style="justify-content:space-between;margin-top:6px">{"".join(f'<div style="text-align:center">{patch(m, 92)}<div class="small" style="font-weight:800">{w}</div></div>' for m, w in moods)}</div>
       <p style="font-weight:600;margin-top:14px">An original mascot: a soft blob with a sprout. Its colour and face copy your mood, and the sprout grows as you look after yourself. Five levels, from Seed to Bloom.</p>
       <div class="kick" style="color:#5136C9;margin-top:18px">Grows with your habits</div><div class="row" style="justify-content:center;gap:24px;margin-top:6px">{"".join(f'<div style="text-align:center">{patch(4.4, 96, level=l, gear=g)}<div class="small" style="font-weight:800">{n}</div></div>' for l, g, n in [(0, [], "Seed"), (1, [], "Sprout"), (2, ["scarf"], "Leafy"), (3, ["headphones"], "Bud"), (4, [], "Bloom")])}</div>
       <div class="so" style="margin-top:18px"><b>Patch's rules:</b> it never looks angry or disappointed in you. At its lowest it looks worried, the way a friend would. Gear (scarf, headphones, beanie) unlocks with sunshine and is purely for fun.</div></div></div>
    <div class="grid g3" style="gap:28px;margin-top:28px">
      <div class="card"><div class="kick">Type</div><div style="font-family:Fredoka;font-weight:700;font-size:58px;line-height:1;margin-top:10px">Fredoka</div><p class="small muted" style="font-weight:600">Headings. Rounded and friendly, still clear at small sizes.</p>
        <div style="font-family:Nunito;font-weight:800;font-size:40px;margin-top:14px">Nunito</div><p class="small muted" style="font-weight:600">Body text. Soft letter shapes, very readable. Both are free (Open Font License).</p></div>
      <div class="card mint"><div class="kick" style="color:#167A4E">Shapes and feel</div><div class="row" style="gap:14px;margin-top:14px"><div style="width:90px;height:90px;border-radius:28px;background:#fff;box-shadow:0 6px 0 #C6EEDB"></div><div style="width:90px;height:56px;border-radius:18px;background:#6C4CF1;box-shadow:0 6px 0 #5136C9"></div><div style="width:56px;height:56px;border-radius:50%;background:#FFD95E"></div></div>
        <p class="small" style="font-weight:600;margin-top:14px">Big round corners, chunky buttons with a "pressable" bottom edge (like Duolingo), one idea per card, lots of space. Words to aim for: <b>soft, playful, kind, quick.</b></p></div>
      <div class="card peach"><div class="kick" style="color:#A33B0C">Accessible from the start</div><ul class="clean" style="margin-top:12px"><li>Text contrast at least 4.5:1 (WCAG 2.2 AA)</li><li>Every tap target at least 44 × 44 pt (Apple HIG)</li><li>Mood shown by face <b>and</b> word <b>and</b> colour, never colour alone</li><li>Respects "reduce motion"</li><li>Emoji are decoration only, always with text</li></ul></div></div>'''
    return page("Stage 1", "Empathise &amp; define", "Mood board: <em>soft, playful, kind</em>",
                "The visual direction before any screens. The brief asks for calm hues like lavender, white and pastel blue. I kept those and added warmth so it doesn't feel like a hospital app.", body, "6 · Mood board")

BOARDS = {"s1-1-research": research, "s1-2-personas": personas, "s1-3-journey": journey, "s1-4-apps": apps, "s1-5-behaviour": behaviour, "s1-6-moodboard": moodboard}
