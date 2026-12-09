<div align="center">

<img src="assets/patch-hero.png" width="150" alt="Patch, the MindPatch mascot">

# MindPatch

**A playful digital detox and wellness planner for students.**
Log your mood, see your screen time, get a small kind plan from an AI that learns your patterns, write down good things, and grow Patch by looking after yourself.

### [▶ Open the working prototype](https://nikhilraimalani-ai.github.io/IADAI203-2505788--NikhilRaimalani/app/) · [Canva clickable version](https://canva.link/u123hn1nrk9a6ih) · [Figma screens and boards](https://www.figma.com/design/DGN0vjQD26KqY3yikwkkU8/MindPatch---Digital-Detox-and-Wellness-Planner?node-id=12-216) · [AI simulation log](ai/sim/behaviour-log.xlsx)

<img src="assets/mindpatch-demo.gif" width="300" alt="Demo: mood slider, AI plan, break, journal and habits">

</div>

| | |
|---|---|
| **Student** | Nikhil Raimalani |
| **Registration number** | 1000496 |
| **Student ID** | 2505788 |
| **CRS** | Artificial Intelligence |
| **Course** | IB Career-related Programme (IBCP) |
| **School** | Udgam School For Children |
| **Assessment** | Year 2 Summative: Critical and Creative Thinking, Scenario 2, MindPatch |

---

## Contents
1. [The idea in one minute](#1-the-idea-in-one-minute)
2. [Research that shaped it](#2-research-that-shaped-it) · Stage 1
3. [Ideas, flow and wireframes](#3-ideas-flow-and-wireframes) · Stage 2
4. [The prototype and its five features](#4-the-prototype-and-its-five-features) · Stage 3
5. [How the AI works](#5-how-the-ai-works) · Stage 4
6. [Testing and two iterations](#6-testing-and-two-iterations) · Stage 5
7. [Ethics and impact](#7-ethics-and-impact)
8. [Run it yourself and what's in this repo](#8-run-it-yourself-and-whats-in-this-repo)
9. [References](#9-references)

---

## 1. The idea in one minute

Students don't need to quit their phones. The research says the problem is the **moments**: stress turning into scrolling at 9 pm, a phone in bed at midnight, checking during maths. MindPatch steps in at those moments.

Every evening a **10-second check-in** (mood slider, then screen time) goes to a small **rule-based AI** that builds a plan of at most three things: a phone-free break with ideas you actually do, a focus block, a gratitude prompt, the phone on the charger. Every plan says **why** in plain words. After **5 days** it learns when your energy dips, which break ideas you do and which days are hardest, and adapts.

**Patch** is an original mascot whose face and colour copy your mood and whose sprout grows with your habits. Streaks take a nap instead of breaking, nothing is ever taken away, and the app is built to be used for about a minute a day.

## 2. Research that shaped it

![Research board](assets/boards/s1-1-research.png)

**Main findings**
- Problematic social media use among 11 to 15 year olds rose from **7% to 11%** between 2018 and 2022 (WHO Europe, HBSC, about 280,000 young people).
- **81%** of Indian school students say studies, exams and results make them anxious (NCERT Manodarpan, 3.79 lakh students).
- Half of teens tracked got **237+ notifications a day** and the median picked up the phone **51 times** (Common Sense Media, 2023).
- Only **3.9%** of mental health app users are still using the app after 15 days (Baumel et al., 2019), so it has to be light and kind.
- Screen time is not simply bad: moderate use is fine (Przybylski & Weinstein, 2017) and bedtime use matters most for sleep (Dibben et al., 2023). So MindPatch targets **when** and **why**, not total hours.
- What works: small limits (Hunt et al., 2018), short breaks (Lambert et al., 2022), a pause before an app opens with an easy way out (Grüning et al., 2023), short guided breathing (Yang et al., 2018), gratitude writing (Emmons & McCullough, 2003).

| Personas and empathy maps | Journey map, problem and How Might We |
|---|---|
| ![Personas](assets/boards/s1-2-personas.png) | ![Journey](assets/boards/s1-3-journey.png) |
| **App review** (Headspace, Forest, Reflectly, one sec, Finch) | **Behaviour science** (Hook model flipped, Fogg, nudges) |
| ![Apps](assets/boards/s1-4-apps.png) | ![Behaviour](assets/boards/s1-5-behaviour.png) |

![Mood board](assets/boards/s1-6-moodboard.png)

> **Problem statement:** students like Aanya don't need to quit their phones. They need help at the exact moments stress turns into scrolling and scrolling eats into sleep, in a way that feels kind, private and quick.

More: [`docs/01-empathise-and-define.md`](docs/01-empathise-and-define.md)

## 3. Ideas, flow and wireframes

| SCAMPER and impact vs effort | User flow |
|---|---|
| ![SCAMPER](assets/boards/s2-1-scamper.png) | ![Flow](assets/boards/s2-2-flow.png) |

![Wireframes](assets/boards/s2-3-wireframes.png)

15 ideas from SCAMPER, 9 kept. Leaderboards, parent dashboards and hard app locks were dropped on purpose because they add pressure. **App flow:** notification → mood → screen time → AI plan → break → reward, with journal, habits, tips, insights and settings in five bottom tabs. More: [`docs/02-ideate-and-sketch.md`](docs/02-ideate-and-sketch.md)

## 4. The prototype and its five features

![All screens](assets/boards/s3-1-screens.png)

The main prototype is a **real working web app** (HTML, CSS, JavaScript, no build step): [open it here](https://nikhilraimalani-ai.github.io/IADAI203-2505788--NikhilRaimalani/app/). On a laptop you get the phone plus a "jump to screen" panel and a live view of the AI's rules; on a phone it fills the screen. The same screens are also in **Canva** as a 20-slide clickable prototype with 81 hotspots ([link](https://canva.link/u123hn1nrk9a6ih), source file [`prototype/MindPatch-Prototype-v1.2.pptx`](prototype/MindPatch-Prototype-v1.2.pptx)). All final screens and every stage board are also in **[Figma](https://www.figma.com/design/DGN0vjQD26KqY3yikwkkU8/MindPatch---Digital-Detox-and-Wellness-Planner?node-id=12-216)** (pages "MindPatch v2 · Hi-fi screens" and "MindPatch v2 · Stage boards").

| # | Feature | In the prototype |
|---|---------|------------------|
| 1 | **Mood logging** | Slider where Patch's face and colour change as you drag; optional tags |
| 2 | **Screen-time dashboard** | Synced or manual entry, goal ring, hourly bars, time by app type |
| 3 | **AI detox planner** | Max 3 items with times and ideas, "Why this plan?", learns after 5 days |
| 4 | **Gratitude journal** | Prompt, lined paper, mood colour, sticker, 2-week colour calendar |
| 5 | **Habit tracker with rewards** | Week dots, streaks that nap, goals, badges, sunshine grows Patch through 5 levels |

Plus simulated notifications ("5-minute breathing break?", "Take a tech-free walk?"), a breathing break timer, rewards, daily tips with the research behind each one, "What Patch learned" and settings with quiet hours and the Tele MANAS helpline.

![Interactions](assets/boards/s3-2-interactions.png)

More: [`docs/03-prototype.md`](docs/03-prototype.md)

## 5. How the AI works

![AI flowchart](assets/boards/s4-1-flowchart.png)

**Inputs:** mood score, screen time, time of day, routine pattern. **Logic:** readable if-then rules, checked top to bottom, then six guardrails. The brief's example rule is R1.

| Rule | When | Then |
|------|------|------|
| S1 | Mood ≤ 2 three check-ins in a row | Support card first (Tele MANAS 14416) |
| **R1** | **Mood < 3 and screen > 2 h** | **20-min break** |
| R2 | Mood ≥ 3 and screen over goal | 10-min break |
| R3 | Mood ≥ 4 and under goal | Praise, no break |
| R4 | Social over budget | 5-second pause before social apps |
| R5 | Mood < 3 | Write one good thing |
| R6 | Study left or deadline ≤ 3 days | 25-min focus block |
| R7 | Every evening | Phone on the charger before bed |

**Guardrails:** quiet hours, max 3 notifications a day, max 3 plan items, "Not now" on everything, ignored nudges rest for 2 days, and the support card always comes first.

**Learning after 5 days:** which break ideas you actually do (with one "new idea" so it never gets stuck), when your energy dips (breaks move 15 min before it), when to remind you (30 min before the dip), and your hardest weekday (gentler plan).

![Learning](assets/boards/s4-3-learning.png)

The 21-day simulation for the persona Aanya ([`ai/sim/behaviour-log.xlsx`](ai/sim/behaviour-log.xlsx), opens in Google Sheets) shows breaks moving from about 9:55 pm (after her dip) to about 8:50 pm (before it) once learning switches on, and walking overtaking stretching as her top idea. **This data is simulated, not from real users.**

The engine is one file ([`ai/engine.js`](ai/engine.js)) used by both the prototype and the tests. `node ai/tests.js` runs **18 tests, all passing**. Future integrations: on-device sentiment analysis of the journal, wearables, calendar sync (all opt-in).

![Pseudocode and rules](assets/boards/s4-2-rules.png)

More: [`docs/04-ai-logic.md`](docs/04-ai-logic.md)

## 6. Testing and two iterations

![Testing](assets/boards/s5-1-testing.png)

I didn't have 2 to 3 testers, so I used cognitive walkthroughs with the personas, a heuristic evaluation (Nielsen), an automated accessibility audit of every screen (axe-core, WCAG 2.2 AA) and the engine tests. 12 findings, all fixed. A ready-to-use [test script](testing/test-script.md) and [feedback form](testing/feedback-form.md) are included for real users.

| | v1.0 | v1.1 | v1.2 |
|--|--:|--:|--:|
| Accessibility errors | 47 | 47 | **0** |
| Tap targets under 44 px | 27 | 27 | **0** |
| Text under 12 px | 39 | 43 | **0** |

| Iteration 1: from the walkthroughs | Iteration 2: from the audit |
|---|---|
| ![Iteration 1](assets/boards/s5-2-iteration1.png) | ![Iteration 2](assets/boards/s5-3-iteration2.png) |

Every version still runs, so the before and after can be checked: add [`?v=1.0`](https://nikhilraimalani-ai.github.io/IADAI203-2505788--NikhilRaimalani/app/?v=1.0) or [`?v=1.1`](https://nikhilraimalani-ai.github.io/IADAI203-2505788--NikhilRaimalani/app/?v=1.1) to the link. Full list: [`testing/findings.md`](testing/findings.md). More: [`docs/05-test-and-iterate.md`](docs/05-test-and-iterate.md)

## 7. Ethics and impact

![Ethics](assets/boards/s5-4-ethics.png)

**Who it helps and how:** students whose phone use spikes with stress get a break at the right moment instead of a lecture; night users get a gentle wind-down instead of parental rules; anxious checkers get a calm, private space and a helpline when they need it.

**What it won't do:** read messages, keep you scrolling, shame you, take rewards away, or pretend to be therapy. Data stays on the phone, sharing is off by default, learning can be reset, and every suggestion explains itself.

## 8. Run it yourself and what's in this repo

Open `app/index.html` in a browser, or use the [live link](https://nikhilraimalani-ai.github.io/IADAI203-2505788--NikhilRaimalani/app/). Nothing to install.

```
node ai/tests.js          # 18 engine tests
node ai/simulate.js       # re-run the 21-day simulation
python3 ai/log_to_xlsx.py # rebuild the spreadsheet
python3 tools/audit.py "?v=1.2" testing/audit-v12.json   # accessibility audit (needs Playwright + axe-core)
```

```
app/          the working prototype (index.html, app.js, app.css, iter2.css)
ai/           engine.js, tests.js, simulate.js, sim/ (behaviour log JSON + XLSX)
shared/       design tokens and Patch, the mascot (patch.js draws it in SVG)
fonts/        Fredoka and Nunito (Open Font License)
assets/       boards for every stage, screenshots, demo GIF
boards/       the HTML and Python that build the boards
docs/         one write-up per stage
testing/      findings, audit results, test script, feedback form
prototype/    the PowerPoint file imported into Canva
tools/        screenshot, audit, deck and GIF scripts
submission/   submission PDF (IADAI203-2505788-NikhilRaimalani.pdf)
```

## 9. References

Baumel, A., Muench, F., Edan, S., & Kane, J. M. (2019). Objective user engagement with mental health apps: Systematic search and panel-based usage analysis. *Journal of Medical Internet Research, 21*(9), e14567. https://doi.org/10.2196/14567

Brooke, J. (1996). SUS: A "quick and dirty" usability scale. In P. W. Jordan et al. (Eds.), *Usability evaluation in industry* (pp. 189–194). Taylor & Francis.

Common Sense Media. (2023). *Constant companion: A week in the life of a young person's smartphone use.* https://www.commonsensemedia.org/press-releases/teens-are-bombarded-with-hundreds-of-notifications-a-day

Deque Systems. (2024). *axe-core* (Version 4.10) [Computer software]. https://github.com/dequelabs/axe-core

Dibben, G. O., Martin, A., Shore, C. B., et al. (2023). Adolescents' interactive electronic device use, sleep and mental health: A systematic review of prospective studies. *Journal of Sleep Research.* https://pmc.ncbi.nlm.nih.gov/articles/PMC10909457/

Emmons, R. A., & McCullough, M. E. (2003). Counting blessings versus burdens: An experimental investigation of gratitude and subjective well-being in daily life. *Journal of Personality and Social Psychology, 84*(2), 377–389.

Eyal, N. (2014). *Hooked: How to build habit-forming products.* Portfolio.

Fogg, B. J. (2009). A behavior model for persuasive design. *Persuasive '09.* https://behaviormodel.org/

Grüning, D. J., Riedel, F., & Lorenz-Spreen, P. (2023). Directing smartphone use through the self-nudge app one sec. *PNAS, 120*(8), e2213114120. https://doi.org/10.1073/pnas.2213114120

Hunt, M. G., Marx, R., Lipson, C., & Young, J. (2018). No more FOMO: Limiting social media decreases loneliness and depression. *Journal of Social and Clinical Psychology, 37*(10), 751–768.

Johnson, S., & Rosenfield, M. (2023). 20-20-20 rule: Are these numbers justified? *Optometry and Vision Science, 100*(1).

Lally, P., van Jaarsveld, C. H. M., Potts, H. W. W., & Wardle, J. (2010). How are habits formed: Modelling habit formation in the real world. *European Journal of Social Psychology, 40*(6), 998–1009.

Lambert, J., Barnstable, G., Minter, E., Cooper, J., & McEwan, D. (2022). Taking a one-week break from social media improves well-being, depression, and anxiety. *Cyberpsychology, Behavior, and Social Networking, 25*(5), 287–293.

Mark, G. (2023). *Attention span: A groundbreaking way to restore balance, happiness and productivity.* Hanover Square Press.

NCERT Manodarpan. (2022). *Mental health and well-being of school students: A survey.* Reported in Scroll.in: https://scroll.in/latest/1032277/

Nielsen, J. (1994). Heuristic evaluation. In J. Nielsen & R. L. Mack (Eds.), *Usability inspection methods* (pp. 25–62). Wiley.

Odgers, C. L., & Jensen, M. R. (2020). Adolescent mental health in the digital age: Facts, fears, and future directions. *Journal of Child Psychology and Psychiatry, 61*(3), 336–348.

OECD. (2023). *PISA 2022 results (Volume II).* OECD Publishing.

Przybylski, A. K., & Weinstein, N. (2017). A large-scale test of the Goldilocks hypothesis. *Psychological Science, 28*(2), 204–215.

Sauro, J. (2011). *A practical guide to the System Usability Scale.* Measuring Usability LLC.

Thakkar, A., Gupta, A., & De Sousa, A. (2024). Artificial intelligence in positive mental health: A narrative review. *Frontiers in Digital Health, 6*, 1280235. https://pmc.ncbi.nlm.nih.gov/articles/PMC10982476/

Thaler, R. H., & Sunstein, C. R. (2008). *Nudge: Improving decisions about health, wealth, and happiness.* Yale University Press.

W3C. (2023). *Web Content Accessibility Guidelines (WCAG) 2.2.* https://www.w3.org/TR/WCAG22/

Wharton, C., Rieman, J., Lewis, C., & Polson, P. (1994). The cognitive walkthrough method: A practitioner's guide. In J. Nielsen & R. L. Mack (Eds.), *Usability inspection methods* (pp. 105–140). Wiley.

WHO Regional Office for Europe. (2024). *Teens, screens and mental health* (HBSC 2022). https://www.who.int/europe/news-room/25-09-2024-teens--screens-and-mental-health

Yang, E., Schamber, E., Meyer, R. M. L., & Gold, J. I. (2018). Happier Healers: Randomized controlled trial of mobile mindfulness for stress management. *Journal of Alternative and Complementary Medicine, 24*(5), 505–513.

**Tools:** HTML, CSS, JavaScript, Node.js, Python, Playwright, python-pptx, openpyxl, axe-core, Canva, Figma. Fonts: Fredoka and Nunito (Open Font License). Patch is an original character drawn in code.
