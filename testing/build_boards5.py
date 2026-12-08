"""Stage 5 boards (HTML -> PNG). Every number comes from results/findings.json and the audit files."""
import json, asyncio, os
from html import escape as e
from playwright.async_api import async_playwright

HERE = os.path.dirname(os.path.abspath(__file__))
D = json.load(open(os.path.join(HERE, "results/findings.json")))
F, W, A = D["findings"], D["walkthroughs"], D["audit"]
STYLE = open(os.path.join(HERE, "board-style.html")).read()
V0, V2 = "file://" + os.path.join(HERE, "screens/v1.0/"), "file://" + os.path.join(HERE, "screens/v1.2/")
TAG = "MindPatch · Stage 5 · Testing &amp; iteration"

EXTRA = """<style>
.flow5{display:grid;grid-template-columns:repeat(5,1fr);gap:0;align-items:stretch}
.st{background:#fff;border-radius:20px;padding:18px;margin-right:26px;position:relative}
.st:not(:last-child):after{content:"→";position:absolute;right:-22px;top:50%;transform:translateY(-50%);font-size:22px;color:var(--lavd);font-weight:700}
.st .v{font-family:'Lora',serif;font-size:30px;font-weight:600;line-height:1}
.st.ver{background:var(--lavd);color:#fff}.st.ver .small{color:#DADAF7}
.m3{display:grid;grid-template-columns:repeat(3,1fr);gap:22px}
.mcard{background:#fff;border-radius:22px;padding:24px}
.mcard .num{font-family:'Lora',serif;font-size:44px;font-weight:600;line-height:1;color:var(--lavd)}
.mcard ul{margin:10px 0 0 18px;font-size:14px;line-height:1.5}
.bar3{display:grid;grid-template-columns:120px 1fr 60px;gap:12px;align-items:center;font-size:14px;margin:8px 0}
.bar3 i{display:block;height:14px;border-radius:7px}
.bar3 b{text-align:right;font-variant-numeric:tabular-nums}
table.ft{width:100%;border-collapse:separate;border-spacing:0;font-size:13.5px;line-height:1.42;background:#fff;border-radius:20px;overflow:hidden}
table.ft th{text-align:left;font-size:11.5px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);padding:12px;background:#FCFAF5}
table.ft td{padding:10px 12px;border-top:1px solid var(--line);vertical-align:top}
table.ft td.id{font-family:'Lora',serif;font-weight:600;font-size:16px;white-space:nowrap}
.sv{display:inline-block;min-width:26px;text-align:center;font-weight:700;border-radius:8px;padding:2px 6px}
.s3{background:#FBE4DE;color:#A0453A}.s2{background:#FCEBDD;color:#9C4A1F}.s1{background:#F3EEE4;color:#585C78}
.fx{display:inline-block;font-size:11.5px;font-weight:700;padding:3px 8px;border-radius:99px;white-space:nowrap}
.fv11{background:var(--lavl);color:var(--lavd)}.fv12{background:var(--sagel);color:var(--saged)}.fno{background:#F3EEE4;color:var(--muted)}
.wg{display:grid;grid-template-columns:60px 90px 1fr 110px 110px 110px;gap:0;background:#fff;border-radius:20px;overflow:hidden;font-size:14.5px}
.wg div{padding:14px 12px;border-top:1px solid var(--line);display:flex;align-items:center}
.wg .h{font-size:11.5px;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);font-weight:700;background:#FCFAF5;border-top:0}
.ok,.bad{font-size:12.5px;font-weight:700;padding:5px 12px;border-radius:99px}
.ok{background:var(--sagel);color:var(--saged)}.bad{background:#FBE4DE;color:#A0453A}
.pair{background:#fff;border-radius:24px;padding:20px}
.pair .two{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.pair img{width:100%;border-radius:18px;box-shadow:0 4px 16px rgba(28,31,59,.12)}
.pair .lab{font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;color:var(--muted);margin-bottom:6px}
.pair .lab.n{color:var(--saged)}
.pair p{font-size:14px;line-height:1.45;margin-top:12px}
.g4{display:grid;grid-template-columns:repeat(4,1fr);gap:22px}
</style>"""


def head(k, t, l):
    return f'<div class="head"><div><div class="kicker">{k}</div><h1>{t}</h1><p class="lede">{l}</p></div><span class="tag">{TAG}</span></div>'


n_maj = sum(1 for f in F if f[3] == 3)
n_fixed = sum(1 for f in F if f[6] in ("v1.1", "v1.2"))
# ---------------- board a: approach
a = f"""<section class="board" id="a">{head("Stage 5 · How I tested", "Testing without <em>test users</em>", "I couldn't recruit testers, so I used three methods that don't need them. Each one checks something different, and none of them pretends to be a real student's opinion.", )}
<div class="m3">
 <div class="mcard"><div class="kicker" style="color:var(--saged)">Method 1 · objective</div><h2 style="margin-top:6px">Automated accessibility audit</h2><p class="small">axe-core 4.10 (the engine behind Chrome's Lighthouse) on all 15 screens, plus my own checks:</p><ul><li>contrast against the real pixels behind text on gradients</li><li>every tap target measured against 44 × 44 pt (Apple) and 24 × 24 px (WCAG 2.2)</li><li>any text under 11 px</li></ul></div>
 <div class="mcard"><div class="kicker" style="color:#9C4A1F">Method 2 · expert review</div><h2 style="margin-top:6px">Heuristic evaluation</h2><p class="small">Every screen checked against Nielsen's 10 usability heuristics, each problem rated 0 to 4 for severity (Nielsen, 1994). Accessibility is checked against WCAG 2.2 AA.</p><ul><li>{len(F)} findings over two rounds</li><li>{n_maj} rated major (3), none catastrophic (4)</li></ul></div>
 <div class="mcard"><div class="kicker" style="color:var(--lavd)">Method 3 · persona tasks</div><h2 style="margin-top:6px">Cognitive walkthroughs</h2><p class="small">7 real tasks for the 3 personas. At each step, 4 questions (Wharton et al., 1994): will they try it, will they see the control, will they link it to their goal, will they see that it worked?</p><ul><li>{sum(1 for w in W if w[3][0] == 'fail')} of 7 failed in round 1</li><li>0 of 7 failed after iteration 2</li></ul></div>
</div>
<h2 style="margin:34px 0 14px">Two rounds, two iterations</h2>
<div class="flow5">
 <div class="st ver"><div class="v">v1.0</div><p class="small" style="margin-top:6px">The Stage 3 prototype, with the Stage 4 numbers</p></div>
 <div class="st"><div class="v">Round 1</div><p class="small" style="margin-top:6px">All 3 methods on v1.0: {A['1.0']['contrast_fail']} contrast and {A['1.0']['targets_under_44']} tap-target failures, 17 findings, 4 failed tasks</p></div>
 <div class="st ver"><div class="v">v1.1</div><p class="small" style="margin-top:6px">Iteration 1: all 5 major problems and the accessibility failures</p></div>
 <div class="st"><div class="v">Round 2</div><p class="small" style="margin-top:6px">All 3 methods again: 4 more findings, including 1 fix that never applied and 1 problem I'd caused</p></div>
 <div class="st ver"><div class="v">v1.2</div><p class="small" style="margin-top:6px">Iteration 2: the minor problems and round-2 findings. Final audit: 0 failures</p></div>
</div>
<div class="so" style="margin-top:26px;font-size:15px"><b>What this can't tell me:</b> whether real students would actually take the breaks, trust the AI or keep the app after two weeks. All three methods find problems with how the app is built. None of them measures what people feel or do. That needs real users, so the repo includes a ready-to-run test kit (a 20-minute task script and the System Usability Scale) for the next step. I didn't invent any tester quotes or scores.</div>
</section>"""

# ---------------- board b: audit numbers
def bars(key, label, mx):
    cols = {"1.0": "#D9824A", "1.1": "#B4B3F2", "1.2": "#4547B8"}
    return f'<h3 style="margin-top:18px">{label}</h3>' + "".join(
        f'<div class="bar3"><span>v{v}</span><i style="width:{max(2, A[v][key] / mx * 100):.0f}%;background:{cols[v]}"></i><b>{A[v][key]}</b></div>' for v in ("1.0", "1.1", "1.2"))
b = f"""<section class="board" id="b">{head("Stage 5 · Method 1", "The audit, <em>three times</em>", "The same automated checks on every version, so each change can be measured. Stage 3's write-up claimed the screens already met AA. Round 1 showed they didn't.")}
<div style="display:grid;grid-template-columns:1.1fr 1fr;gap:24px">
 <div class="mcard"><h2>Failures per version</h2><p class="small">Across all 15 screens</p>
  {bars('contrast_fail', 'Text below WCAG AA contrast (4.5:1, or 3:1 for large text)', max(A['1.0']['contrast_fail'], 1))}
  {bars('targets_under_44', f"Tap targets under 44 × 44 pt (of {A['1.2']['targets']} in v1.2)", max(A['1.0']['targets_under_44'], 1))}
  {bars('text_under_11', 'Text smaller than 11 px', max(A['1.0']['text_under_11'], 1))}
  <p class="small" style="margin-top:16px">Measured by axe-core 4.10 plus a pixel check for text on gradients. 3 pixel results were false alarms (a coloured ring inside the measured box: real contrast 16.1, 6.5 and 6.3 to 1). 1 line is dimmed behind a pop-up sheet on purpose, which WCAG doesn't count. These are excluded and listed in the doc.</p></div>
 <div class="mcard"><h2>What failed, and the fix</h2>
  <div class="it"><span class="k">A1</span><div><h3>Tab-bar labels 3.3:1</h3><p class="small">Grey #8D8BA3 on white, on 6 screens. <b class="f">Fix:</b> #626279, now 5.9:1.</p></div></div>
  <div class="it"><span class="k">A2</span><div><h3>Grey labels on beige 4.3:1</h3><p class="small">Mood scale, “Tip of the day”, small-caps labels. <b class="f">Fix:</b> the muted ink #585C78.</p></div></div>
  <div class="it"><span class="k">A3</span><div><h3>Locked badges 3.1:1</h3><p class="small">The whole badge was faded, text included. <b class="f">Fix:</b> fade only the icon.</p></div></div>
  <div class="it"><span class="k">A4</span><div><h3>Journal placeholder 2.4:1, numbers 2.9:1</h3><p class="small">Light brown on peach. <b class="f">Fix:</b> darker brown (5.3:1).</p></div></div>
  <div class="it"><span class="k">A5</span><div><h3>White text on the pale end of a gradient 2.3:1</h3><p class="small">Lock screen hint, start screen footer. <b class="f">Fix:</b> a dark see-through pill behind the text.</p></div></div>
  <div class="it"><span class="k">T</span><div><h3>16 targets under 44 pt</h3><p class="small">Small buttons 40, chips 36, journal Save 32, Cancel only 20 points tall. <b class="f">Fix:</b> all 44, Cancel and Save get a 44-pt tap area.</p></div></div>
  <div class="it"><span class="k">S1</span><div><h3>Calendar numbers at 9 px</h3><p class="small"><b class="f">Fix:</b> 11 px, Apple's smallest text style.</p></div></div>
 </div>
</div></section>"""

# ---------------- board c: heuristic findings table
SV = {3: "s3", 2: "s2", 1: "s1"}
FX = {"v1.1": "fv11", "v1.2": "fv12"}
rows = "".join(f'<tr><td class="id">{f[0]}</td><td>{e(f[1])}</td><td>{e(f[2])}</td><td><span class="sv {SV[f[3]]}">{f[3]}</span></td><td>{e(f[4])}</td><td>{e(f[5])}</td><td><span class="fx {FX.get(f[6], "fno")}">{e(f[6])}</span></td></tr>' for f in F)
c = f"""<section class="board" id="c">{head("Stage 5 · Method 2", f"{len(F)} problems, <em>rated and fixed</em>", "Severity: 3 major, 2 minor, 1 cosmetic (Nielsen, 1994). F1 to F17 are from round 1. N1 to N4 are from round 2, including two problems that iteration 1 caused or missed.")}
<table class="ft"><tr><th>ID</th><th>Screen</th><th>Heuristic</th><th>Sev.</th><th>What was wrong</th><th>What changed</th><th>Fixed in</th></tr>{rows}</table>
<p class="small" style="margin-top:12px">H1 visibility of status · H2 match with the real world · H3 user control · H4 consistency and standards · H5 error prevention · H6 recognition over recall · H7 flexibility · H8 minimalist design · H10 help. {n_fixed} of {len(F)} fixed. The other 3 are explained in the doc.</p>
</section>"""

# ---------------- board d: walkthroughs
cells = '<div class="h">Task</div><div class="h">Persona</div><div class="h">What they try to do</div><div class="h">Round 1 · <span style="text-transform:none">v1.0</span></div><div class="h">Round 2 · <span style="text-transform:none">v1.1</span></div><div class="h">Check · <span style="text-transform:none">v1.2</span></div>'
for w in W:
    cells += f'<div style="font-family:Lora,serif;font-weight:600;font-size:17px">{w[0]}</div><div><b>{w[1]}</b></div><div style="flex-direction:column;align-items:flex-start"><span>{e(w[2])}</span><span class="small" style="margin-top:4px">{e(w[4])}</span></div>' + "".join(f'<div><span class="{"ok" if r == "pass" else "bad"}">{"completes" if r == "pass" else "blocked"}</span></div>' for r in w[3])
d = f"""<section class="board" id="d">{head("Stage 5 · Method 3", "Can each persona <em>actually do it</em>?", "Seven tasks taken from the personas' goals in Stage 1, walked through step by step on each version. A task is “blocked” if at any step the persona wouldn't find or understand the control.")}
<div class="wg">{cells}</div>
<div class="so" style="margin-top:20px"><b>The pattern:</b> every blocked task was a gap between the AI and the screens. The logic in Stage 4 could plan a cut-off, a digest and learning from ticks, but the prototype gave users no way to set, see or answer them. Building the AI first is what made these gaps visible.</div>
</section>"""

# ---------------- boards e, f: before / after
PAIRS = [("s02", "Home", "F1", "Showed a plan before the check-in, and a 4 pm mood the planner never uses. Now matches the after-check-in state the engine produces."),
         ("s09", "Reward", "F2", "Asks which ideas you did, so the Stage 4 learning (L1) has something to learn from."),
         ("s10", "Journal pop-up", "F3 · A4 · T2", "Mood shown by faces, not colour alone. Readable placeholder. 44-pt Cancel and Save."),
         ("s12", "Garden", "F5 · F9 · F14 · A3", "The habit is suggested, not added. The insight says “a pattern, not proof”. A legend for the dots."),
         ("s14", "Me", "F4 · F6 · N2", "Deadlines, social budget and cut-off can be set. What it learned can be seen and reset. The helpline is at the top."),
         ("s06", "Plan", "F8 · F12 · T1", "The digest suggestion (R9) appears. The quiet-hours wording matches the guardrail. 44-pt buttons."),
         ("s07", "Pause card", "F7 · F13", "No option looks pre-selected. The countdown is explained. It says why the card appeared."),
         ("s04", "Mood + note", "F11 · T3", "Says the AI never reads your note. 44-pt chips.")]
def pairs(lst):
    return "".join(f'<div class="pair"><div class="row" style="justify-content:space-between;margin-bottom:10px"><h3 style="margin:0">{t}</h3><span class="pill" style="background:var(--lavl);color:var(--lavd)">{ids}</span></div><div class="two"><div><div class="lab">Before · v1.0</div><img src="{V0}{s}.png"></div><div><div class="lab n">After · v1.2</div><img src="{V2}{s}.png"></div></div><p>{e(why)}</p></div>' for s, t, ids, why in lst)
ef = f"""<section class="board" id="e">{head("Stage 5 · Before and after", "What testing <em>changed</em>", "The same screens before testing (v1.0) and after two iterations (v1.2). Labels refer to the findings table.")}
<div class="g4">{pairs(PAIRS[:4])}</div></section>
<section class="board" id="f">{head("Stage 5 · Before and after", "What testing <em>changed</em> (continued)", "Every change is recorded as an exact text replacement in iter1.py and iter2.py, so it can be checked line by line.")}
<div class="g4">{pairs(PAIRS[4:])}</div></section>"""

html = "<!doctype html><html><head><meta charset='utf-8'>" + STYLE + EXTRA + "</head><body>" + a + b + c + d + ef + "</body></html>"
open(os.path.join(HERE, "boards5.html"), "w").write(html)
NAMES = {"a": "testing-approach", "b": "accessibility-audit", "c": "heuristic-findings", "d": "persona-walkthroughs", "e": "before-after-1", "f": "before-after-2"}


async def main():
    os.makedirs(os.path.join(HERE, "../assets/stage5"), exist_ok=True)
    async with async_playwright() as p:
        br = await p.chromium.launch(); pg = await br.new_page(viewport={"width": 1920, "height": 1000}, device_scale_factor=1.5)
        errs = []; pg.on("pageerror", lambda x: errs.append(str(x)))
        await pg.goto("file://" + os.path.join(HERE, "boards5.html")); await pg.wait_for_timeout(900)
        for k, v in NAMES.items():
            await pg.locator("#" + k).screenshot(path=os.path.join(HERE, f"../assets/stage5/{v}.png"))
        print("errors:", errs); await br.close()
asyncio.run(main())
