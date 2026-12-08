# MindPatch: a calmer way to live with your phone

**A digital detox and wellness planner for students, designed from research, built as a clickable prototype, run by a small explainable AI and tested in two rounds.**

| | |
|---|---|
| **Student** | Nikhil Raimalani |
| **Registration number** | *(add your registration number)* |
| **Student ID** | 2505788 |
| **CRS** | Artificial Intelligence |
| **Course** | IB Career-related Programme (IBCP) |
| **School** | *(add your school name)* |
| **Assessment** | Year 2 Summative: Critical and Creative Thinking, Scenario 2 "MindPatch" |

### Try it

| What | Link |
|---|---|
| Clickable prototype (Canva, 15 screens) | *(add the Canva view link after importing `prototype/MindPatch-Stage3-Prototype.pptx`)* |
| Clickable prototype (PDF backup, works in any PDF viewer) | [`prototype/MindPatch-Stage3-Prototype-clickable.pdf`](prototype/MindPatch-Stage3-Prototype-clickable.pdf) |
| Low-fi wireframes (Figma) | [Stage 2 wireframes in Figma](https://www.figma.com/design/DGN0vjQD26KqY3yikwkkU8) |
| AI planner simulator (runs the real rules in your browser) | [https://nikhilraimalani-ai.github.io/IADAI203-2505788--NikhilRaimalani/simulator/](https://nikhilraimalani-ai.github.io/IADAI203-2505788--NikhilRaimalani/simulator/) (or open [`simulator/index.html`](simulator/index.html) after downloading) |

![All 15 screens of the MindPatch prototype](assets/stage3/all-screens.png)

---

## Contents

1. [The problem](#1-the-problem)
2. [Research findings](#2-research-findings)
3. [Ideas and flow](#3-ideas-and-flow)
4. [The prototype](#4-the-prototype)
5. [The AI logic](#5-the-ai-logic)
6. [Testing and iteration](#6-testing-and-iteration)
7. [Ethics and privacy](#7-ethics-and-privacy)
8. [What's in this repo](#8-whats-in-this-repo)
9. [How to run the code](#9-how-to-run-the-code)
10. [References](#10-references)
11. [Tools and acknowledgements](#11-tools-and-acknowledgements)

Each stage has a full write-up in [`docs/`](docs/). This README is the short version.

---

## 1. The problem

> **Students aged 15 to 20 often turn to their phones when they're stressed or tired. It brings quick relief, but it costs them sleep, focus and mood. Current tools either show a guilt-inducing number or block apps, so students ignore them or stop using them. MindPatch needs to notice these moments using mood, phone use and timetable, and offer one small, better action, without judging the student.**

The numbers behind it:
- Problematic social media use among 11 to 15 year olds rose from 7% in 2018 to 11% in 2022 (WHO Regional Office for Europe, 2024).
- Half the teens in one study got 237 or more notifications a day, and the median teen picked up their phone 51 times a day (Common Sense Media, 2023).
- In India, 81% of 3.79 lakh school students said studies, exams and results make them anxious (NCERT Manodarpan, 2022).

But the research also says screen time isn't simply bad. Moderate use is fine (Przybylski & Weinstein, 2017), and total hours explain very little of teen wellbeing (Odgers & Jensen, 2020). **So MindPatch focuses on *when* and *why* the phone is used, not on a target number of hours.**

---

## 2. Research findings

*Full write-up: [`docs/01-empathize-and-define.md`](docs/01-empathize-and-define.md)*

I had no one to survey, so Stage 1 uses only published research, national surveys and public user reviews. I didn't make up any survey data.

**Seven insights**

| # | Insight | Evidence |
|---|---|---|
| 1 | Students don't need to quit their phones. They need to avoid the *bad* moments: late nights, study time, stress-scrolling | Przybylski & Weinstein (2017); Dibben et al. (2023) |
| 2 | Stress is often what starts the scroll | NCERT Manodarpan (2022); Eyal (2014) |
| 3 | Willpower loses to app design | Eyal (2014); Mark (2023); Common Sense Media (2023) |
| 4 | Messages alone don't change behaviour; a moment of friction with an easy way out does | Grüning et al. (2023) |
| 5 | Small limits and short breaks work | Hunt et al. (2018); Lambert et al. (2022) |
| 6 | People leave wellness apps fast: a median of 3.9% are still active after 15 days | Baumel et al. (2019) |
| 7 | Just seeing your own pattern helps | Hunt et al. (2018) |

**Three personas** (composites, not real people):

| | Aanya, 16, "the stress scroller" | Rohan, 19, "the social gamer" | Meher, 15, "the anxious checker" |
|---|---|---|---|
| Pattern | Scrolls when IA stress hits, sleeps around 12:30 | Games with friends from 10 pm to 2 am | Picks up her phone 100+ times a day |
| Needs | To step away *at the stress moment* | A cut-off he agrees with, no guilt | Calm, privacy, control |

![Personas and empathy maps](assets/stage1/personas-empathy-maps.png)

**Seven design principles** guided every later decision:
1. Nudge, never nag.
2. Every prompt comes with an action.
3. Small and specific.
4. Timing over totals.
5. Progress pauses, it never breaks.
6. The app should make you use it less.
7. Private by default.

More boards: [research overview](assets/stage1/research-overview.png) · [behaviour science](assets/stage1/behaviour-science.png) · [5-app evaluation](assets/stage1/app-evaluation.png) · [journey maps](assets/stage1/journey-maps.png) · [problem definition](assets/stage1/define-problem.png) · [mood board](assets/stage1/mood-board.png)

---

## 3. Ideas and flow

*Full write-up: [`docs/02-ideate-and-flow.md`](docs/02-ideate-and-flow.md)*

Social apps run on a loop (trigger, action, variable reward, investment). Instead of fighting that loop with blockers, MindPatch runs a **healthier loop at the same moments: Notice → Pause → Replace → Reflect.** Each of the five required features fits one step.

I used two techniques:
- **SCAMPER** generated 16 ideas.
- An **idea-scoring matrix** (evidence, persona fit, effort, ethics) narrowed them to 11 built, 1 later and 4 rejected. Any idea scoring 1 on ethics was rejected whatever its total. That's why there's no hard app-blocker and no AI "therapist".

![Concept loop and mind map](assets/stage2/concept-loop-mind-map.png)

More: [SCAMPER](assets/stage2/scamper.png) · [idea selection](assets/stage2/idea-selection.png) · [architecture and user flows](assets/stage2/architecture-user-flows.png) · [nudge map](assets/stage2/nudge-map.png) · [10 low-fi wireframes](assets/stage2/wireframes-lowfi.png)

---

## 4. The prototype

*Full write-up: [`docs/03-prototype.md`](docs/03-prototype.md) · How to open it in Canva: [`docs/HOW-TO-IMPORT-INTO-CANVA.md`](docs/HOW-TO-IMPORT-INTO-CANVA.md)*

15 iPhone screens with 63 tappable links. The version here is **v1.2, after testing** (section 6).

| Required feature | Screens | What happens |
|---|---|---|
| Mood logging | 03, 04, 10, 11 | 10-second check-in: a face, optional tags, a private note. Moods colour the journal calendar |
| Screen-time dashboard | 05 | Today vs your goal, *when* you used it, by category, against your own social budget |
| AI detox planner | 06, 07 | Tonight's plan with "Why this plan?", a pause card before chosen apps, every item skippable |
| Gratitude journal | 10, 11 | A pop-up after a break: up to three good things, saved only on the phone |
| Habit tracker with rewards | 09, 12 | A plant that grows, "12 of 14 days" instead of streaks, badges, suggested habits |

The **animated interactions** are:
- the mood slider and faces;
- the journal pop-up sheet;
- the pause card;
- a breathing circle ([`prototype/MindPatch-breathing-break.gif`](prototype/MindPatch-breathing-break.gif));
- two simulated notifications on the lock screen: "Quick check-in?" and "5-minute breathing break? You've been on screens for 50 minutes straight."

**Design:**
- **Colours:** a calm "Dusk" palette (warm paper, indigo, sage, sky, apricot), with no red anywhere.
- **Type:** DM Sans, with Lora for the journal.
- **Accessibility:** every text pair passes WCAG AA, and every tap target is at least 44 pt. Both were checked by tools in Stage 5.

**Why Canva:** I started in Figma, which still holds the Stage 2 wireframes. The free plan's limits stopped the hi-fi build, so I built every screen to exact sizes, converted them into an editable PowerPoint file and imported it into Canva. The clickable PDF is a backup.

---

## 5. The AI logic

*Full write-up: [`docs/04-ai-logic.md`](docs/04-ai-logic.md) · Code: [`ai/`](ai/) · Try it: [`simulator/index.html`](simulator/index.html)*

MindPatch uses **13 if-then rules with 6 fixed guardrails on top, plus simple learning from the user's own history that starts after 5 days.** I chose this over a neural network for four reasons:
- one student gives at most 14 data points in two weeks;
- every plan has to explain itself;
- the data stays on the phone;
- the users are teenagers, so the safety limits must be fixed.

**The rule from the brief, exactly:**

```
R1  IF mood < 3 AND screen time > 2 hours  THEN  20-minute phone-free break, first in tonight's plan
```

Other rules add a focus block before a deadline (R4), a wind-down an hour before sleep (R5), pause cards when you're over your social budget (R6), a cut-off you set yourself (R11), a group-chat digest for anxious checking (R9) and a support card with Tele MANAS 14416 if mood stays low for 3 check-ins (S1). Every threshold is in one file, [`ai/rules.json`](ai/rules.json).

**The guardrails come first, every time.** They are: no notifications in quiet hours or study blocks; at most 3 a day; at most 3 plan items; pause cards only for apps you picked, at most once per 30 minutes; always a "Not now"; and the support card always comes first. Learning can never change them.

![Flowcharts](assets/stage4/flowcharts.png)

**What it learns after 5 days:**
- which break ideas you actually do (with one optional "New idea" to try, so it doesn't get stuck);
- when you really check in;
- which nudges to rest after you skip them 3 times;
- what a heavy day means for you;
- one weekly pattern, worded as "a pattern, not proof".

**Testing the logic:**
- **37 unit tests** cover every rule at its exact edges. For example, mood 2 with 121 minutes fires R1, but 120 minutes doesn't.
- A **parity check** shows the browser simulator gives the same answers as the Python engine on all **12,023** test cases.
- A **simulation** ran 500 fortnights per persona, each with learning off and on over the same days. Learning helped where the defaults fit badly, by about +5 to +8 points for Rohan and Meher. For Aanya, whose defaults already fit, it cost about 2 points. Building it caught **7 real problems** in my first versions, all fixed.

The simulated people are my assumptions, written down in [`ai/personas.json`](ai/personas.json). The simulation tests the logic. It can't show that the app helps real students.

![Worked example: Aanya's evening](assets/stage4/worked-example-aanya.png)

---

## 6. Testing and iteration

*Full write-up: [`docs/05-testing-and-iteration.md`](docs/05-testing-and-iteration.md) · Code and data: [`testing/`](testing/)*

I couldn't recruit testers, so I used three standard methods that don't need users. I didn't invent any feedback.

| Method | v1.0 (round 1) | v1.2 (after 2 iterations) |
|---|---|---|
| **Automated accessibility audit**: axe-core 4.10 plus pixel contrast and tap-target checks | 36 contrast failures, 16 tap targets under 44 pt | 0 and 0 |
| **Heuristic evaluation**: Nielsen's 10 heuristics, severity 0 to 4 | 17 findings, 5 major | 18 of 21 fixed (the other 3 explained) |
| **Cognitive walkthroughs**: 7 persona tasks | 4 tasks blocked | All 7 can be completed |

What the two iterations changed:
- **Iteration 1** fixed every major problem. For example:
  - Home showed a plan before the check-in;
  - you couldn't tell the app which break ideas you did, which the AI needs to learn;
  - there was nowhere to set a deadline or cut-off;
  - a habit was added without asking.
- **Round 2** caught a fix that had silently never applied, and a button I had made worse.
- **Iteration 2** fixed those, plus the minor problems.

The biggest lesson: every blocked task was a gap between what the AI could do and what the screens let you do.

![Before and after](assets/stage5/before-after-1.png)

More: [testing approach](assets/stage5/testing-approach.png) · [accessibility audit](assets/stage5/accessibility-audit.png) · [all findings](assets/stage5/heuristic-findings.png) · [walkthroughs](assets/stage5/persona-walkthroughs.png) · [before and after 2](assets/stage5/before-after-2.png)

**Next step:** a ready-to-run test with 5 real students (20 minutes, 7 tasks, the System Usability Scale) is in Appendix A of the Stage 5 doc.

---

## 7. Ethics and privacy

- **Private by default.** Mood, journal and history stay on the phone. Screen time arrives only as minutes per app category. A weekly summary is off unless you choose who sees it.
- **The AI never reads the journal or your notes,** and the screen says so.
- **Nothing is ever blocked.** Every nudge has "Not now" or "Open anyway", the same size as the main button.
- **No guilt.** No red, no broken streaks. I scanned all 1,157 words on the screens for blame words and found one plain fact.
- **Not therapy.** If mood stays low, MindPatch points to real people (Tele MANAS 14416, free and 24/7), and learning can never switch that off.
- **Honest data.** No invented survey answers, tester quotes or scores. Simulated data is labelled as simulated wherever it appears.

---

## 8. What's in this repo

```
├── README.md                  this file
├── docs/                      the full write-up for each stage
│   ├── 01-empathize-and-define.md
│   ├── 02-ideate-and-flow.md
│   ├── 03-prototype.md
│   ├── 04-ai-logic.md
│   ├── 05-testing-and-iteration.md
│   └── HOW-TO-IMPORT-INTO-CANVA.md
├── assets/                    every board and screenshot, by stage (stage1 … stage5)
├── prototype/                 PowerPoint file for Canva, clickable PDF, breathing animation (GIF, MP4)
├── ai/                        rules.json, the Python engine, tests, simulation and its results
├── simulator/                 the AI planner in one web page (same rules, same answers)
├── testing/                   Stage 5: audit tool, findings, iteration scripts, all 3 versions of the screens
├── source/                    the scripts that drew the boards and built the prototype files
└── submission/                the submission document
```

---

## 9. How to run the code

You need Python 3.9 or newer. Node.js is only needed for the parity test and the audit.

```bash
# the AI: unit tests and the simulation (standard library only)
cd ai
python3 tests.py            # 37 tests
python3 simulate.py         # about 1 minute, writes results/
python3 parity_test.py      # needs Node.js: checks the simulator matches Python

# the simulator: just open simulator/index.html in a browser

# the accessibility audit (needs Playwright and Node.js)
cd ../testing/tools && npm install && cd ..
python3 tools/audit.py screens-v1.2.html results/audit-v1.2.json
```

**Publishing the simulator for free:** in the repo's Settings → Pages, choose the `main` branch. The simulator is then at https://nikhilraimalani-ai.github.io/IADAI203-2505788--NikhilRaimalani/simulator/

---

## 10. References

Each stage doc cites these in the text. This is the full list in APA 7th edition.

American Academy of Ophthalmology. (n.d.). *Nation's ophthalmologists offer tips for easing eye strain from too much screen time* [News release]. https://aao.org/newsroom/news-releases/detail/protect-your-eyes-in-home-office

Apple. (n.d.). *Human interface guidelines: Accessibility*. https://developer.apple.com/design/human-interface-guidelines/accessibility

Apple. (n.d.). *Technical Q&A QA1561: How do I programmatically quit my iOS application?* https://developer.apple.com/library/archive/qa/qa1561/_index.html

Baumel, A., Muench, F., Edan, S., & Kane, J. M. (2019). Objective user engagement with mental health apps: Systematic search and panel-based usage analysis. *Journal of Medical Internet Research, 21*(9), e14567. https://doi.org/10.2196/14567

Brooke, J. (1996). SUS: A "quick and dirty" usability scale. In P. W. Jordan, B. Thomas, B. A. Weerdmeester, & I. L. McClelland (Eds.), *Usability evaluation in industry* (pp. 189–194). Taylor & Francis.

Card, S. K., Moran, T. P., & Newell, A. (1980). The keystroke-level model for user performance time with interactive systems. *Communications of the ACM, 23*(7), 396–410.

Common Sense Media. (2023). *Constant companion: A week in the life of a young person's smartphone use.* https://www.commonsensemedia.org/press-releases/teens-are-bombarded-with-hundreds-of-notifications-a-day

Deque Systems. (2024). *axe-core* (Version 4.10) [Computer software]. https://github.com/dequelabs/axe-core

Dibben, G. O., Martin, A., Shore, C. B., et al. (2023). Adolescents' interactive electronic device use, sleep and mental health: A systematic review of prospective studies. *Journal of Sleep Research.* https://pmc.ncbi.nlm.nih.gov/articles/PMC10909457/

Emmons, R. A., & McCullough, M. E. (2003). Counting blessings versus burdens: An experimental investigation of gratitude and subjective well-being in daily life. *Journal of Personality and Social Psychology, 84*(2), 377–389.

Eyal, N. (2014). *Hooked: How to build habit-forming products.* Portfolio.

Fogg, B. J. (2009). A behavior model for persuasive design. *Persuasive '09.* https://behaviormodel.org/

Grüning, D. J., Riedel, F., & Lorenz-Spreen, P. (2023). Directing smartphone use through the self-nudge app one sec. *PNAS, 120*(8), e2213114120. https://doi.org/10.1073/pnas.2213114120

Hunt, M. G., Marx, R., Lipson, C., & Young, J. (2018). No more FOMO: Limiting social media decreases loneliness and depression. *Journal of Social and Clinical Psychology, 37*(10), 751–768.

Johnson, S., & Rosenfield, M. (2023). 20-20-20 rule: Are these numbers justified? *Optometry and Vision Science, 100*(1).

Joseph, J., Varghese, A., VR, V., Dhandapani, M., Grover, S., Sharma, S., Khakha, D., Mann, S., & Varkey, B. P. (2021). Prevalence of internet addiction among college students in the Indian setting: A systematic review and meta-analysis. *General Psychiatry, 34*(4), e100496. https://gpsych.bmj.com/content/34/4/e100496

Lahtinen, O., Aaltonen, J., Kaakinen, J., Franklin, L., & Hyönä, J. (2023). The effects of app-based mindfulness practice on the well-being of university students and staff. *Current Psychology, 42*(6), 4412–4421.

Lally, P., van Jaarsveld, C. H. M., Potts, H. W. W., & Wardle, J. (2010). How are habits formed: Modelling habit formation in the real world. *European Journal of Social Psychology, 40*(6), 998–1009.

Lambert, J., Barnstable, G., Minter, E., Cooper, J., & McEwan, D. (2022). Taking a one-week break from social media improves well-being, depression, and anxiety. *Cyberpsychology, Behavior, and Social Networking, 25*(5), 287–293.

Mark, G. (2023). *Attention span: A groundbreaking way to restore balance, happiness and productivity.* Hanover Square Press.

NCERT Manodarpan. (2022). *Mental health and well-being of school students: A survey.* Reported in Scroll.in: https://scroll.in/latest/1032277/

Nielsen, J. (1994). Heuristic evaluation. In J. Nielsen & R. L. Mack (Eds.), *Usability inspection methods* (pp. 25–62). Wiley.

Nielsen, J. (2000). *Why you only need to test with 5 users*. Nielsen Norman Group. https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/

Odgers, C. L., & Jensen, M. R. (2020). Adolescent mental health in the digital age: Facts, fears, and future directions. *Journal of Child Psychology and Psychiatry, 61*(3), 336–348.

OECD. (2023). *PISA 2022 results (Volume II).* OECD Publishing.

OECD. (2024). *Students, digital devices and success.* OECD Publishing.

Przybylski, A. K., & Weinstein, N. (2017). A large-scale test of the Goldilocks hypothesis. *Psychological Science, 28*(2), 204–215.

Saleem, S. M., & Jan, S. S. (2024). A cross-sectional study of mental health effects of excessive screen time and social media use among Indian adolescents and young adults. *Journal of Nature and Science of Medicine, 7*(3), 210–217.

Sauro, J. (2011). *A practical guide to the System Usability Scale: Background, benchmarks & best practices*. Measuring Usability LLC.

Silverman, J., & Barasch, A. (2023). On or off track: How (broken) streaks affect consumer decisions. *Journal of Consumer Research, 49*(6), 1095–1117.

Sutton, R. S., & Barto, A. G. (2018). *Reinforcement learning: An introduction* (2nd ed.). MIT Press.

Talens-Estarelles, C., Cerviño, A., García-Lázaro, S., Fogelton, A., Sheppard, A., & Wolffsohn, J. S. (2023). The effects of breaks on digital eye strain, dry eye and binocular vision: Testing the 20-20-20 rule. *Contact Lens and Anterior Eye, 46*(2), 101744. https://doi.org/10.1016/j.clae.2022.101744

Thaler, R. H., & Sunstein, C. R. (2008). *Nudge: Improving decisions about health, wealth, and happiness.* Yale University Press.

W3C. (2023). *Web Content Accessibility Guidelines (WCAG) 2.2*. https://www.w3.org/TR/WCAG22/

Wharton, C., Rieman, J., Lewis, C., & Polson, P. (1994). The cognitive walkthrough method: A practitioner's guide. In J. Nielsen & R. L. Mack (Eds.), *Usability inspection methods* (pp. 105–140). Wiley.

WHO Regional Office for Europe. (2024). *Teens, screens and mental health* (HBSC 2022). https://www.who.int/europe/news-room/25-09-2024-teens--screens-and-mental-health

Yang, E., Schamber, E., Meyer, R. M. L., & Gold, J. I. (2018). Happier Healers: Randomized controlled trial of mobile mindfulness for stress management. *Journal of Alternative and Complementary Medicine, 24*(5), 505–513.

---

## 11. Tools and acknowledgements

- **Design and prototyping:** Figma (Stage 2 wireframes), Canva (hi-fi prototype), HTML/CSS for exact screen layouts.
- **Code:** Python 3 (engine, simulation, tests, image building), JavaScript (simulator), Playwright (rendering), python-pptx (Canva export), axe-core 4.10 (accessibility audit).
- **Fonts:** DM Sans and Lora (Google Fonts, Open Font License).
- **AI assistance:** *(write how you used AI tools, as your school's academic integrity policy asks)*
