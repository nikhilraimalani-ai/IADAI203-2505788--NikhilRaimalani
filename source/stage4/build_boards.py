"""Builds the Stage 4 boards (HTML -> PNG). All numbers come from ../ai/rules.json and ../ai/results."""
import json, asyncio, os
from html import escape as e
from playwright.async_api import async_playwright

RULES = json.load(open("../../ai/rules.json"))
RES = json.load(open("../../ai/results/summary.json"))
TUNE = json.load(open("../../ai/results/prior_tuning.json"))
EX = json.load(open("../../ai/results/aanya_example_learning.json"))
D14 = EX[13]
P = D14["plan"]
SCR = "file://" + os.path.abspath("../../assets/stage3/screens") + "/"
STYLE = open("../stage2/style.css.html").read()

EXTRA = """<style>
.cols3{display:grid;grid-template-columns:1fr 1.15fr 1fr;gap:28px}
.inp{display:flex;gap:14px;align-items:flex-start;padding:16px 0;border-top:1px solid var(--line)}
.inp:first-of-type{border-top:0}
.ico{width:44px;height:44px;border-radius:14px;display:grid;place-items:center;font-size:22px;flex:none}
.from{font-size:12px;color:#8C8B9F;margin-top:4px}
.layer{border-radius:18px;padding:16px 18px;margin-top:12px}
.layer h3{display:flex;justify-content:space-between;align-items:center}
.layer .ids{font-size:12px;font-weight:700;letter-spacing:.04em;color:var(--muted)}
.down{text-align:center;color:var(--lavd);font-weight:700;font-size:20px;margin:6px 0 -4px}
.out{display:grid;grid-template-columns:52px 1fr;gap:16px;align-items:center;padding:9px 0;border-top:1px solid var(--line)}
.out:first-of-type{border-top:0}
.out img{width:52px;border-radius:9px;box-shadow:0 2px 10px rgba(28,31,59,.12)}
.never{display:grid;grid-template-columns:repeat(6,1fr);gap:16px;margin-top:24px}
.never div{background:#fff;border-radius:18px;padding:16px;font-size:14.5px;line-height:1.4}
.never b{display:block;color:#A0453A;font-size:12px;letter-spacing:.08em;text-transform:uppercase;margin-bottom:6px}
.rgrid{display:grid;grid-template-columns:repeat(4,1fr);gap:20px}
.rule{background:#fff;border-radius:20px;padding:20px;display:flex;flex-direction:column;gap:8px}
.rid{font-family:'Lora',serif;font-size:26px;font-weight:600;line-height:1}
.rtop{display:flex;justify-content:space-between;align-items:center}
.lab{font-size:11px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:#8C8B9F;margin-top:4px}
.rule p{font-size:14px;line-height:1.42}
.rule .src{margin-top:auto;padding-top:6px}
.gr{display:grid;grid-template-columns:repeat(3,1fr);gap:12px}
.gr div{background:#fff;border-radius:16px;padding:14px 16px;font-size:14px;line-height:1.4;border-left:4px solid var(--lavd)}
.lgrid{display:grid;grid-template-columns:repeat(5,1fr);gap:18px}
.lc{background:#fff;border-radius:20px;padding:20px}
.lc .rid{font-size:24px;color:var(--lavd)}
.lc p{font-size:14px;line-height:1.45;margin-top:6px}
.lc .eg{margin-top:10px;font-size:13px;background:var(--lavl);border-radius:12px;padding:10px 12px;line-height:1.4}
table.sc{border-collapse:collapse;font-size:14px;width:100%}
table.sc th{text-align:left;font-size:11.5px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);padding:6px 8px;border-bottom:1px solid var(--line)}
table.sc td{padding:7px 8px;border-bottom:1px solid var(--line)}
table.sc td.n{text-align:right;font-variant-numeric:tabular-nums}
.bar{height:8px;border-radius:4px;background:var(--lavd)}
.it{display:grid;grid-template-columns:44px 1fr;gap:14px;padding:13px 0;border-top:1px solid var(--line)}
.it:first-child{border-top:0}
.it .k{font-family:'Lora',serif;font-size:22px;font-weight:600;color:var(--lavd)}
.it p{font-size:14px;line-height:1.45}
.it b.f{color:var(--saged)}
table.tr{border-collapse:separate;border-spacing:0;width:100%;font-size:14px}
table.tr td{padding:9px 10px;border-top:1px solid var(--line);vertical-align:top;line-height:1.4}
table.tr td.id{font-family:'Lora',serif;font-weight:600;font-size:17px;width:44px}
.yes{display:inline-block;font-size:11.5px;font-weight:700;padding:3px 8px;border-radius:99px;background:var(--sagel);color:var(--saged)}
.no{display:inline-block;font-size:11.5px;font-weight:700;padding:3px 8px;border-radius:99px;background:#F3EEE4;color:var(--muted)}
.kv{display:grid;grid-template-columns:150px 1fr;gap:6px 14px;font-size:14.5px;line-height:1.4}
.kv dt{color:var(--muted);font-weight:600}
.shots{display:grid;grid-template-columns:repeat(3,1fr);gap:16px}
.shots img{width:100%;border-radius:22px;box-shadow:0 6px 24px rgba(28,31,59,.14)}
.cap{font-size:13px;color:var(--muted);margin-top:8px;line-height:1.35}
.cap b{color:var(--ink)}
svg{display:block}
</style>"""

def head(kicker, title, lede, tag):
    return f'<div class="head"><div><div class="kicker">{kicker}</div><h1>{title}</h1><p class="lede">{lede}</p></div><span class="tag">{tag}</span></div>'

TAG = "MindPatch · Stage 4 · AI logic"
SIM = '<span class="pill" style="background:#FCEBDD;color:#9C4A1F">Simulated data</span>'

# ---------------------------------------------------------------- A overview
inputs = [("🙂", "#ECECFC", "Mood, 1 to 5, plus optional tags", "Stressed, tired, calm... and a short note if you want", "You, about 10 seconds an evening"),
          ("📱", "#E5EFF8", "Screen time", "Total · social apps · sessions of 40+ min · pickups · use after 11 pm", "The phone's own screen-time data, or typed in by hand"),
          ("🗓️", "#E4F0E6", "Your week", "Study blocks · sleep goal · quiet hours · deadlines · social budget · apps to pause · cut-off", "Set once by you, changed any time in Me"),
          ("↩️", "#FCEBDD", "What you did last time", "Breaks started or skipped · ideas ticked · notifications answered or ignored", "Logged on the phone, nowhere else")]
outs = [("s06", "Tonight's plan", "Up to 3 items with a time each, plus “Why this plan?”"),
        ("s01", "Push notifications", "Check-in, and a breathing break after 50 min straight"),
        ("s07", "Pause card", "Before a picked app, in focus time or late at night"),
        ("s08", "Break ideas", "Your top 3 ideas, plus one optional new idea"),
        ("s12", "Habit idea + weekly insight", "“Phone outside the bedroom” · mood the day after a break"),
        ("s14", "Support card", "Tele MANAS 14416, if mood stays low")]
A = f"""<section class="board" id="a">{head("Stage 4 · AI logic", "How MindPatch's <em>AI</em> thinks", "It's a small set of if-then rules with safety limits on top, plus some simple learning from your own history that starts after 5 days. Everything runs on the phone and every decision can be explained in one sentence.", TAG)}
<div class="cols3">
 <div class="card"><h2>What it sees</h2><p class="small">Four inputs. Nothing from the journal, ever.</p>
 {''.join(f'<div class="inp"><div class="ico" style="background:{bg}">{ic}</div><div><h3>{t}</h3><p class="small">{d}</p><div class="from">{f}</div></div></div>' for ic,bg,t,d,f in inputs)}
 <div class="so" style="background:#FBE4DE;margin-top:10px"><b style="color:#A0453A">What it never reads:</b> journal text · messages · photos · location · contacts · what you watched or who you talked to. Screen time arrives only as minutes per app category.</div></div>
 <div class="card" style="background:#FCFAF5"><h2>How it decides</h2><p class="small">Four layers, checked in this order.</p>
  <div class="layer" style="background:#FCEBDD"><h3>Guardrails <span class="ids">G1 to G6</span></h3><p class="small">Quiet hours · max 3 notifications a day · max 3 plan items · pause-card limits · always a way out · safety first. <b>Learning can never change these.</b></p></div>
  <div class="down">↓</div>
  <div class="layer" style="background:#fff;border:1.5px solid var(--line)"><h3>Rules <span class="ids">S1 · R1 to R11 · C1</span></h3><p class="small">13 if-then rules stored in <code>rules.json</code>. For example, R1 from the brief: <b>if mood &lt; 3 and screen time &gt; 2 h, suggest a 20-min break.</b></p></div>
  <div class="down">↓</div>
  <div class="layer" style="background:#E5EFF8"><h3>Planner <span class="ids">time slots</span></h3><p class="small">Puts what fired into tonight's free time: the break first, a focus block in the gap, wind-down 1 h before sleep. Nothing overlaps. Then it writes “Why this plan?” from the rules that fired.</p></div>
  <div class="down">↓</div>
  <div class="layer" style="background:#ECECFC"><h3>Learning <span class="ids">L1 to L5 · from day 6</span></h3><p class="small">Which break ideas you actually do · when you really check in · what a heavy day means for you · which nudges to rest · one weekly pattern.</p></div>
  <div class="so" style="margin-top:18px;font-size:14.5px;background:#fff;border:1.5px solid var(--line)"><b>Why rules and not a neural network?</b> One person gives the app 5 to 14 data points in two weeks, which is far too few to train a model. The plan also has to explain itself (“Why this plan?”), the data is private and stays on the phone, and the users are teenagers, so safety limits have to be fixed and checkable. Rules with simple learning on top fit all four of those needs. A bigger model could come later, once there is consented data from many users.</div>
 </div>
 <div class="card"><h2>What you see</h2><p class="small">Every output is a screen in the Stage 3 prototype.</p>
 {''.join(f'<div class="out"><img src="{SCR}{s}.png"><div><h3>{t}</h3><p class="small">{d}</p></div></div>' for s,t,d in outs)}</div>
</div>
<div class="never">
 <div><b>Never</b>sends your data off the phone</div>
 <div><b>Never</b>reads your journal</div>
 <div><b>Never</b>blocks an app. “Open anyway” is always there</div>
 <div><b>Never</b>diagnoses or acts like a therapist</div>
 <div><b>Never</b>uses guilt (“you used too much”)</div>
 <div><b>Never</b>switches off the support card</div>
</div>

</section>"""

# ---------------------------------------------------------------- B flowcharts
planner_svg = open("planner.svg").read()
live_svg = open("live.svg").read()
G = RULES["guardrails"]
B = f"""<section class="board" id="b">{head("Stage 4 · Flowcharts", "From check-in to <em>tonight's plan</em>", "Left: what happens after the evening check-in. Right: the two things that can happen during the day, a push notification or a pause card. The guardrails are checked first, every time.", TAG)}
<div style="display:grid;grid-template-columns:800px 1fr;gap:32px;align-items:start">
 <div class="card" style="padding:24px 18px">{planner_svg.replace('width="', 'data-w="', 1).replace('height="', 'data-h="', 1).replace('<svg ', '<svg style="width:100%;height:auto" ', 1)}</div>
 <div>
  <div class="card" style="padding:24px 18px"><h2 style="margin:0 0 12px 12px">During the day</h2>{live_svg.replace('width="', 'data-w="', 1).replace('height="', 'data-h="', 1).replace('<svg ', '<svg style="width:100%;height:auto" ', 1)}</div>
  <h2 style="margin:30px 0 12px">The six guardrails</h2>
  <div class="gr">{''.join(f'<div><b>{g["id"]} {e(g["name"])}</b><br>{e(g["rule"])}</div>' for g in G)}</div>
  <div class="so" style="margin-top:18px"><b>Why guardrails come first:</b> rules and learning decide <i>what</i> to suggest. Guardrails decide <i>whether anything may be shown at all</i>. Keeping them separate means a learning mistake can make a suggestion less useful, but it can never make the app pushier, show it at night or hide the support card.</div>
 </div>
</div></section>"""

# ---------------------------------------------------------------- C rules
TYPE = {"safety": ("#FCEBDD", "#9C4A1F", "safety"), "plan": ("#E5EFF8", "#255480", "plan item"), "live": ("#ECECFC", "#4547B8", "notification"),
        "setting": ("#E4F0E6", "#2D6A4F", "setting"), "tip": ("#F3EEE4", "#585C78", "tip"), "habit": ("#E4F0E6", "#2D6A4F", "habit idea"), "reward": ("#FCEBDD", "#9C4A1F", "reward")}
cards = []
for r in RULES["rules"]:
    bg, fg, lab = TYPE[r["type"]]
    hl = ' style="outline:2.5px solid #4547B8"' if r["id"] == "R1" else ""
    extra = '<span class="pill" style="background:#4547B8;color:#fff;margin-left:6px">from the brief</span>' if r["id"] == "R1" else ""
    cards.append(f'<div class="rule"{hl}><div class="rtop"><span class="rid">{r["id"]}</span><span><span class="pill" style="background:{bg};color:{fg}">{lab}</span>{extra}</span></div>'
                 f'<h3 style="margin:0">{e(r["name"])}</h3><div class="lab">If</div><p>{e(r["when"])}</p><div class="lab">Then</div><p>{e(r["then"])}</p>'
                 f'<div class="lab">Why</div><p class="small">{e(r["why"])}</p><div class="src">{e(r["source"])}</div></div>')
C = f"""<section class="board" id="c">{head("Stage 4 · Rules", "Thirteen rules, each with a <em>reason</em>", "Every rule is written in plain words, tied to research or to a persona, and stored in one file (rules.json). Changing a threshold never means touching code.", TAG)}
<div class="rgrid">{''.join(cards)}
<div class="rule" style="grid-column:span 3;background:#FCFAF5;border:1.5px solid var(--line)"><h3>The numbers at a glance</h3><p class="small">All in rules.json. Most come from the brief, a study or a persona. The ones marked * are my own starting choices, to be checked in testing.</p>
<table class="sc" style="margin-top:6px"><tr><th>Number</th><th>Used for</th><th>Number</th><th>Used for</th><th>Number</th><th>Used for</th></tr>
<tr><td>mood &lt; 3, 2 h</td><td>R1 (from the brief)</td><td>50 min*</td><td>R3 long session</td><td>3 a day</td><td>G2 notifications</td></tr>
<tr><td>5 h*</td><td>R2/R5 heavy day</td><td>40 min × 3*</td><td>R7 tired eyes</td><td>30 min</td><td>G4 pause-card gap</td></tr>
<tr><td>30 min</td><td>R6 social budget (Hunt)</td><td>7 days*</td><td>R4 deadline window</td><td>3 skips → 3 days</td><td>G5 rest rule</td></tr>
<tr><td>60 min*</td><td>R5 wind-down</td><td>25 to 45 min*</td><td>R4 focus block</td><td>5 days, 3 check-ins</td><td>learning starts</td></tr>
<tr><td>80 pickups</td><td>R9 (median teen: 51)</td><td>2.5 h before sleep*</td><td>C1 first check-in time</td><td>8</td><td>L1 starting guess (tuned in simulation)</td></tr>
</table></div>
</div></section>"""

# ---------------------------------------------------------------- D learning
sc = P["state"]["activity_scores"]
ACT = RULES["activities"]
rows = "".join(f'<tr><td>{ACT[a]["emoji"]} {ACT[a]["short"]}</td><td class="n">{v["shown"]}</td><td class="n">{v["done"]}</td><td class="n">{RULES["default_activity_prior"][a]:.2f}</td>'
               f'<td class="n"><b>{v["score"]:.3f}</b></td><td style="width:120px"><div class="bar" style="width:{v["score"] * 120:.0f}px"></div></td></tr>'
               for a, v in sorted(sc.items(), key=lambda kv: -kv[1]["score"]))
k = RULES["limits"]["prior_strength"]
L = [("L1", "Break ideas you actually do", "Each idea on the break screen is ticked or not. Its score is (times done + starting guess × 8) ÷ (times shown + 8). The top 3 are shown first.", f"Meher's breathing round reaches her top 3 in {RES['meher']['favourite_after_6_weeks']['share_in_top3'] * 100:.0f}% of 6-week runs. Rohan's walks only in {RES['rohan']['favourite_after_6_weeks']['share_in_top3'] * 100:.0f}%: he starts few breaks, so there is little to learn from."),
     ("L1b", "Try one new idea", "An idea that is never shown can never be learned about. So every break adds one optional “New idea” line. Untried ideas take turns, each at most twice. It never replaces an idea you already do.", f"Day 14: Aanya's new idea is “{ACT[P['items'][0]['new_idea']]['short'].lower()}”."),
     ("L2", "When you really check in", "The check-in notification moves to 5 minutes before the middle of your last 5 real check-in times. It still never goes inside quiet hours or a study block.", "Aanya: 9:15 pm at first, then about 9:40 pm from day 6."),
     ("L3", "Rest what you skip", "A nudge skipped or ignored 3 times in a row is rested for 3 days, so it doesn't turn into nagging. The support card is never rested.", "From the Stage 2 nudge rules."),
     ("L4", "What a heavy day means for you", "For the okay-mood break (R2): above 5 h, or your own usual + 10% if that is lower. The line can only move down. For a heavy user, a normal day is still a heavy day.", "Meher (about 4.5 h) gets the short break on her heavier days.")]
L5 = P["state"]["insight"]
Dd = f"""<section class="board" id="d">{head("Stage 4 · Behaviour learning", "What changes <em>after 5 days</em>", "For the first 5 days MindPatch only watches and uses its starting guesses. From day 6, with at least 3 check-ins, it adapts to how you actually behave. The rules and guardrails stay exactly the same.", TAG)}
<div class="lgrid">{''.join(f'<div class="lc"><span class="rid">{i}</span><h3 style="margin-top:6px">{t}</h3><p>{d}</p><div class="eg">{x}</div></div>' for i,t,d,x in L)}</div>
<div style="display:grid;grid-template-columns:1.55fr 1fr;gap:24px;margin-top:24px">
 <div class="card"><div style="display:flex;justify-content:space-between;align-items:center"><h2>Aanya's first fortnight</h2>{SIM}</div><p class="small" style="margin-bottom:14px">24 November to 7 December, one simulated run. The last day is the exact day shown in the prototype.</p>{open("chart-fortnight.svg").read().replace('<svg ', '<svg style="width:100%;height:auto" ', 1)}</div>
 <div class="card"><h2>What it knows on 7 December</h2><p class="small">Break-idea scores for Aanya (L1). The starting guess counts as {k} pretend tries.</p>
  <table class="sc" style="margin-top:10px"><tr><th>Idea</th><th style="text-align:right">Shown</th><th style="text-align:right">Done</th><th style="text-align:right">Guess</th><th style="text-align:right">Score</th><th></th></tr>{rows}</table>
  <div class="so"><b>L5 weekly insight:</b> on the day after an evening break her mood was <b>{L5['diff']:+.1f}</b> points higher ({L5['n_break']} days after a break vs {L5['n_none']} days without). It's only shown with at least 3 days on each side, and it's worded as a pattern, not a cause: with this little data it could easily be chance.</div>
 </div>
</div></section>"""

# ---------------------------------------------------------------- E results
it = [("1", "Rohan's learning almost never switched on", "The check-in went out at 9 pm, but Rohan winds down after 11, so he rarely checked in. Learning was on by day 14 in only 47% of runs.", "Start the check-in 2.5 h before the sleep goal. Learning now switches on in over 99% of runs, usually on day 6."),
      ("2", "Learning made Aanya worse", "Her break-start rate fell from 84% to 78%. The default order already suited her, and 3 or 4 data points were mostly noise.", "Add a starting guess that the data has to outvote. She still loses 1 to 2 points, which is the cost of learning when the defaults already fit."),
      ("3", "Pause-card picks were read as dislikes", "Choosing stretch on the card counted as “not water”. Options lower down lost just because of where they sat.", "Learn only from the break screen, where each idea is ticked on its own."),
      ("4", "The heavy-day line went up to about 7 h", "Personalising it upwards would have meant heavy users almost never got the short break.", "The line can only move down (Goldilocks research)."),
      ("5", "Rohan's favourite break was never shown", "Walks weren't in the default top 3, so the app could never find out he likes them.", "Add a “New idea” slot (explore vs exploit)."),
      ("6", "The new idea replaced a good one, and got stuck", "It only counted as tried if the break was started, and it made starting less likely.", "Make it an optional extra line on both break types, offered at most twice, with untried ideas taking turns."),
      ("7", "Late check-ins counted as ignored", "Checking in 25 minutes after the nudge counted as ignoring it, so the rest rule muted the check-in for 3 days.", "Count it as answered if she checks in that evening.")]
tune = "".join((f'<tr style="background:#ECECFC;font-weight:700">' if kk == "8" else "<tr>") + f'<td class="n">{kk}</td>' + "".join(f'<td class="n">{v * 100:+.1f}</td>' for v in TUNE[kk].values()) + "</tr>" for kk in TUNE)
E = f"""<section class="board" id="e">{head("Stage 4 · Testing the logic", "Does the learning <em>help</em>? A simulation", "I ran the engine on 500 simulated fortnights for each persona, once with learning off and once with it on, over exactly the same days. Simulated people only show whether the logic behaves sensibly. They can't show that MindPatch helps real students.", TAG)}
<div class="card">{SIM}<div style="height:12px"></div>{open("chart-dumbbell.svg").read().replace('<svg ', '<svg style="width:100%;height:auto" ', 1)}</div>
<div class="card" style="margin-top:24px"><h2>Learning over six weeks</h2><p class="small" style="margin-bottom:14px">Learning helps most where the starting guesses fit badly (Rohan, Meher). For Aanya they already fit, so learning can only lose a little.</p>{open("chart-weekly.svg").read().replace('<svg ', '<svg style="width:100%;height:auto" ', 1)}
 <div class="so" style="margin-top:14px"><b>Limit:</b> learning can only go as fast as the person uses the app. Rohan starts about one break a week, so in 6 weeks his favourite idea (a walk) was shown {RES['rohan']['favourite_after_6_weeks']['avg_times_shown']:.0f} time on average and reached his top 3 in only {RES['rohan']['favourite_after_6_weeks']['share_in_top3'] * 100:.0f}% of runs. Asking “which breaks would you actually do?” at sign-up could fix this, and is worth testing in Stage 5.</div></div>
<div style="display:grid;grid-template-columns:1fr 1.25fr;gap:24px;margin-top:24px">
 <div class="card"><h2>How stubborn should the starting guess be?</h2><p class="small">Change in break ideas done over 6 weeks, learning on vs off, in percentage points (200 runs each). A weak guess learns fast but jumps at noise. A strong one is safe but slow.</p>
  <table class="sc" style="margin-top:12px"><tr><th style="text-align:right">Strength</th><th style="text-align:right">Aanya</th><th style="text-align:right">Rohan</th><th style="text-align:right">Meher</th></tr>{tune}</table>
  <p class="small" style="margin-top:12px"><b>I picked 8.</b> It keeps Aanya's loss to about {-TUNE['8']['aanya'] * 100:.0f} point and still gives Rohan {TUNE['8']['rohan'] * 100:+.0f} and Meher {TUNE['8']['meher'] * 100:+.0f}. At 16, learning becomes too slow to matter.</p>
  <h2 style="margin-top:30px">What this simulation can't tell us</h2>
  <div class="it"><span class="k">a</span><div><p>The people are made up. How often they check in and which breaks they like are <b>my assumptions</b>, written down in <code>personas.json</code> so they can be questioned.</p></div></div>
  <div class="it"><span class="k">b</span><div><p>I <b>assumed</b> a break lifts next-day mood by 0.5 to 0.8 points. So the +0.8 insight only shows that the insight code works. It isn't evidence that breaks help.</p></div></div>
  <div class="it"><span class="k">c</span><div><p>Real users get bored, have bad weeks and delete apps. Across 93 mental-health apps, a median of only 3.9% of users were still active after 15 days (Baumel et al., 2019). None of that is modelled.</p></div></div>
  <div class="it"><span class="k">d</span><div><p>So the simulation tests the <b>logic</b>: rules fire when they should, guardrails hold, and learning moves the right way. Whether MindPatch <b>helps</b> needs real people (Stage 5 and beyond).</p></div></div>
 </div>
 <div class="card"><h2>What the simulation caught</h2><p class="small">Seven problems I would never have spotted by reading the rules. Each one was fixed and re-tested.</p>
  {''.join(f'<div class="it"><span class="k">{n}</span><div><h3>{t}</h3><p class="small">{w}</p><p><b class="f">Fix:</b> {f}</p></div></div>' for n,t,w,f in it)}</div>
</div></section>"""

# ---------------------------------------------------------------- F worked example
dd = D14
inp = [("Mood", "😕 2 of 5 · Stressed, Tired"), ("Screen time", "6h 20m, social 2h 05m"), ("Long sessions", "50, 44 and 41 minutes"), ("Pickups", "96"),
       ("Deadline", "IA, due Friday (4 days)"), ("Last 5 nights", "3 with 30+ min after 11 pm"), ("Checked in", "9:41 pm (nudge at 9:40)"), ("Learning", "on, day 14, 12 check-ins")]
trace = "".join(f'<tr><td class="id">{x["rule"]}</td><td><span class="{"yes" if x["fired"] else "no"}">{"fired" if x["fired"] else "no"}</span></td><td>{e(x["reason"])}</td></tr>' for x in P["trace"])
F = f"""<section class="board" id="f">{head("Stage 4 · Worked example", "Aanya, Monday 7 December, <em>9:41 pm</em>", "This is the exact evening shown in the prototype. I put her inputs into the engine and the screens show exactly what it gave back, with the same times, the same order of ideas and the same wording.", TAG)}
<div style="display:grid;grid-template-columns:330px 1fr 700px;gap:24px;align-items:start">
 <div class="card"><h2>In</h2><dl class="kv" style="margin-top:12px">{''.join(f'<dt>{a}</dt><dd>{b}</dd>' for a,b in inp)}</dl>
 <div class="so"><b>Earlier that evening:</b> R3 sent “5-minute breathing break?” at 9:16 pm, after 50 minutes straight. It was allowed because the study block ended at 9:00. She didn't open it, so it's still on the lock screen.</div></div>
 <div class="card"><h2>Rule by rule</h2><table class="tr" style="margin-top:10px">{trace}</table></div>
 <div><div class="shots">
  <div><img src="{SCR}s06.png"><div class="cap"><b>Out: the plan.</b> R1 break 9:45, R4 focus block 10:05 for 40 min (the gap before wind-down), R5 wind-down 10:45.</div></div>
  <div><img src="{SCR}s08.png"><div class="cap"><b>Out: break ideas.</b> {", ".join(ACT[a]["short"].lower() for a in P["items"][0]["activities"]).capitalize()} (L1), plus “{ACT[P["items"][0]["new_idea"]]["short"].lower()}” as a new idea (L1b).</div></div>
  <div><img src="{SCR}s07.png"><div class="cap"><b>Out: pause card.</b> R6 turned it on for Instagram. Options: stretch, breathing, water.</div></div>
 </div>
 <div class="so" style="margin-top:18px"><b>Also produced:</b> the 20-20-20 tip (R7, screen 13), the “Phone outside the bedroom” habit idea (R8, screen 12) and a group-chat digest suggestion for tomorrow (R9, on the plan screen since testing, see Stage 5).</div></div>
</div></section>"""

html = "<!doctype html><html><head><meta charset='utf-8'>" + STYLE + EXTRA + "</head><body>" + A + B + C + Dd + E + F + "</body></html>"
open("boards4.html", "w").write(html)

NAMES = {"a": "ai-overview", "b": "flowcharts", "c": "rules", "d": "learning-after-5-days", "e": "simulation-results", "f": "worked-example-aanya"}


async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 1920, "height": 1000}, device_scale_factor=1.5)
        errs = []
        pg.on("pageerror", lambda x: errs.append(str(x)))
        await pg.goto("file://" + os.path.abspath("boards4.html"))
        await pg.wait_for_timeout(800)
        os.makedirs("../../assets/stage4", exist_ok=True)
        for k, v in NAMES.items():
            await pg.locator("#" + k).screenshot(path=f"../../assets/stage4/{v}.png")
        print("errors:", errs)
        await b.close()

asyncio.run(main())
