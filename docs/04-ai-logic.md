# Stage 4: AI logic simulation

**What the brief asks for:** show how MindPatch's AI makes its suggestions, with a flowchart, simple rules (like *"If mood < 3 and screen time > 2 hrs, suggest a 20-min break"*) and how the app learns from behaviour after 5 days.

**What I made:**

| Part | Where |
|---|---|
| Overview of how the AI works | `assets/stage4/ai-overview.png` |
| Two flowcharts (evening planner, live nudges) and the six guardrails | `assets/stage4/flowcharts.png` |
| All 13 rules with their reasons and sources | `assets/stage4/rules.png`, `ai/rules.json` |
| Learning after 5 days | `assets/stage4/learning-after-5-days.png` |
| Simulation results and what they caught | `assets/stage4/simulation-results.png` |
| Worked example: Aanya on the prototype's evening | `assets/stage4/worked-example-aanya.png` |
| Working engine in Python, with tests | `ai/mindpatch_ai.py`, `ai/tests.py` |
| Interactive simulator you can play with | `simulator/index.html` (also published as a web page) |

![How MindPatch's AI thinks](../assets/stage4/ai-overview.png)

---

## 1. Why rules, and not a neural network

My first thought was that "AI" meant a trained model. It doesn't fit here, for four reasons:

1. **Too little data.** One student gives the app one check-in a day, so after two weeks there are at most 14 data points. That isn't enough to train anything.
2. **It has to explain itself.** Every plan comes with "Why this plan?" (a Stage 2 decision). A rule can be explained in one sentence. A model's weights can't.
3. **Privacy.** Everything stays on the phone. Nothing is pooled with other users.
4. **The users are teenagers.** The safety limits (quiet hours, the support card) have to be fixed and testable, not learned.

So MindPatch uses **if-then rules with fixed guardrails on top, plus simple learning from the user's own history**. Expert systems like this are a standard kind of AI. The learning part borrows one idea from reinforcement learning, explore vs exploit (Sutton & Barto, 2018), which I explain in section 6. A bigger model could come later, if many users ever consented to share data.

## 2. What it sees and what it does

**Inputs (four only):**
- **Mood** 1 to 5 plus optional tags, from the 10-second evening check-in.
- **Screen time:** total, social apps, sessions of 40+ minutes, pickups, use after 11 pm. These come from the phone's own screen-time data, or are typed in by hand.
- **The user's week:** study blocks, sleep goal, quiet hours, deadlines, social budget, which apps get a pause card, an optional cut-off. These are set once in Me.
- **What the user did with past suggestions:** breaks started or skipped, ideas ticked, notifications answered or ignored.

**It never reads** the journal, messages, photos, location or contacts, or what was watched. Screen time arrives only as minutes per app category.

**Outputs** are all screens in the Stage 3 prototype: tonight's plan (06), push notifications (01), the pause card (07), break ideas (08), the daily tip (13), the habit idea and weekly insight (12) and the support card (14).

## 3. Guardrails: checked first, every time

| | Guardrail | Rule |
|---|---|---|
| G1 | Quiet hours | No push notifications in quiet hours or study blocks |
| G2 | Daily cap | At most 3 push notifications a day, check-in included |
| G3 | Small plans | At most 3 items in a plan |
| G4 | Pause-card limits | Only for apps the user picked, only in focus/study blocks, after 11 pm or past their cut-off, at most once every 30 minutes |
| G5 | Always a way out | Every nudge has "Not now" or "Open anyway", the same size as the main button. Anything skipped 3 times in a row rests for 3 days |
| G6 | Safety first | The support card comes before everything, and learning can never switch it off |

I kept the guardrails separate from the rules on purpose. Rules and learning decide *what* to suggest. Guardrails decide *whether anything may be shown at all*. That way a learning mistake can make a suggestion less useful, but it can never make the app pushier, show something at night or hide the support card.

## 4. The rules

All thresholds and wording are in one file, `ai/rules.json`, so a rule can be changed without touching code.

| | If | Then | Why |
|---|---|---|---|
| **S1** | Mood 2 or lower on 3 check-ins in a row | Support card first: Tele MANAS 14416, or someone you trust | Low mood that keeps coming back needs a person, not an app |
| **R1** | **Mood below 3 AND over 2 hours on screens** (the brief's rule) | 20-minute phone-free break, first in the plan | A week off social media (Lambert et al., 2022) and 30 min a day (Hunt et al., 2018) both improved wellbeing. A 20-minute break is a much smaller step, so whether it helps is an assumption to test |
| R2 | Mood exactly 3 AND over the user's heavy-day line | One 5-minute break | A smaller ask for an okay day |
| R3 | 50 minutes on the phone without a break | Push: "5-minute breathing break?" | The moment in Aanya's journey map where 50 minutes vanish (Stage 1) |
| R4 | A deadline within 7 days AND 25+ free minutes before wind-down | No-scroll focus block that fills the gap (25 to 45 min) | Friction with an easy way out reduced app openings (Grüning et al., 2023) |
| R5 | Over 5 h on screens, OR 30+ min after 11 pm on 3 of the last 5 nights | Wind-down 60 min before the sleep goal | Device use before bed is linked with worse sleep (Dibben et al., 2023) |
| R6 | Social media over the user's own budget | Pause cards on for their chosen social apps tonight | About 30 min a day reduced loneliness and depression (Hunt et al., 2018) |
| R7 | 3+ sessions of 40+ minutes today | Tip of the day: the 20-20-20 rule | Eye doctors recommend it (AAO). One trial found it helped (Talens-Estarelles et al., 2023) and another questioned it (Johnson & Rosenfield, 2023), so it is only a tip |
| R8 | Late use on 3 of the last 5 nights | Suggest the habit "Phone outside the bedroom" | Removing the prompt is easier than resisting it every night (Fogg, 2009) |
| R9 | 80+ pickups AND a study block tomorrow | Suggest a group-chat digest for tomorrow's study block | The urge to check is the problem for Meher. The median teen picks up the phone 51 times a day (Common Sense Media, 2023) |
| R10 | Any planned action finished | Reward sheet: the plant grows, "N of the last 14 days", one journal line | Celebrating straight after the action helps it stick (Fogg, 2009) |
| R11 | The user set a cut-off | Heads-up 15 min before, wind-down pause card at the cut-off | Rohan's limit is his own, so the app reminds instead of judging |
| C1 | Once a day | Push: quick check-in | The whole plan depends on one honest input a day |

Two changes from Stage 2:
- **R10:** Stage 2 only rewarded breaks on good-mood days. I dropped that condition, because a low day is when the reward matters most.
- **R9:** this now looks at *tomorrow's* study block. By the time of the evening check-in, today's study block is already over.

Some numbers are my own starting choices rather than evidence: 50 min, 40 min × 3, 5 h, 7 days, 25 to 45 min, 60 min, and 2.5 h before sleep for the first check-in. They are marked in `assets/stage4/rules.png` as things to check in testing.

## 5. The flowcharts

![Flowcharts](../assets/stage4/flowcharts.png)

**Evening planner (left).** After the check-in, the app reads today's data and what it has learned, then walks down the decisions. Every "yes" adds one item, and every path rejoins the main line, so the order is always the same. After that, the planner:
- places the items in tonight's free time (the break first, the focus block in the gap, wind-down an hour before sleep, and nothing overlapping);
- keeps the top 3 (G3);
- writes "Why this plan?" using only the rules that fired.

**During the day (right).** A push notification goes out only if it gets past G1, G2 and G5. A pause card appears only if G4 allows it. Every choice is logged without judgement.

## 6. Behaviour learning after 5 days

For the first 5 days the app only collects data and uses its starting guesses. From day 6, as long as there are at least 3 check-ins, five things start adapting. The rules and guardrails stay the same.

| | What it learns | How |
|---|---|---|
| L1 | Which break ideas the user actually does | Each idea on the break screen is ticked or not. Score = (times done + starting guess × 8) ÷ (times shown + 8). The top 3 are shown first |
| L1b | Trying new ideas | An idea that is never shown can never be learned about (the explore vs exploit problem). So each break adds one optional "New idea" line. Untried ideas take turns, each offered at most twice, and a new idea never replaces one the user already does |
| L2 | When the user really checks in | The check-in moves to 5 minutes before the median of their last 5 real check-in times, but never into quiet hours or a study block |
| L3 | What to rest | Anything skipped or ignored 3 times in a row rests for 3 days (except the support card) |
| L4 | What "heavy" means for this user | For R2: 5 h, or the user's own usual + 10% if that is lower. The line can only move down, because heavy use is linked with lower wellbeing whatever your usual is (Przybylski & Weinstein, 2017) |
| L5 | One weekly pattern | Mood the day after an evening break vs other days. It's only shown with at least 3 days on each side, and it's worded as a pattern, not a cause |

![Learning after 5 days](../assets/stage4/learning-after-5-days.png)

**The starting guess.** Without one, two or three noisy days could flip the order of ideas. I tested five strengths (section 8) and chose 8. In practice, an idea needs about 8 real tries before the user's data counts as much as the guess.

## 7. Worked example: the prototype's evening

The Stage 3 planner screen shows Aanya on Monday 7 December at 9:41 pm. I ran the engine on that evening, with 13 days of simulated history before it. **The prototype now shows exactly what the engine gave back.** A test (`PrototypeMatch` in `ai/tests.py`) fails if the two ever drift apart.

![Worked example](../assets/stage4/worked-example-aanya.png)

| Input | Value |
|---|---|
| Mood | 2 of 5, Stressed and Tired |
| Screen time | 6 h 20 m, of which social 2 h 05 m |
| Long sessions | 50, 44 and 41 minutes |
| Deadline | IA, due Friday (4 days) |
| Last 5 nights | 3 with 30+ minutes after 11 pm |

| Rule | Result |
|---|---|
| R1 | fired: mood 2, 6 h 20 m → 20-min break at **9:45 pm** |
| R4 | fired: IA in 4 days, 40 free minutes → focus block **10:05 to 10:45 pm** |
| R5 | fired: over 5 h and 3 late nights → wind-down at **10:45 pm** |
| R6, R7, R8, R9 | fired: pause cards for Instagram and YouTube, the 20-20-20 tip, the "phone outside the bedroom" habit, a digest suggestion |
| L1 | break ideas: stretch, water, breathing round, plus "look out of a window" as a new idea |
| L2 | check-in nudge at 9:40 pm (she checked in at 9:41) |

**Building the engine found a mistake in my Stage 3 prototype.** The focus block ran from 10:10 to 10:55 pm, but the wind-down started at 10:45, so they overlapped. The engine can't produce that, because it fills the gap before wind-down, which gave 10:05 to 10:45. I also replaced the numbers I had made up in Stage 3 with the simulation's output:
- the garden now shows 12 of 14 days, 7 breaks and 13 check-ins;
- the insight now says "+0.8 the day after a break" (it used to say 1.2);
- the badge now says "5 breaks" (it used to say 14);
- the journal's mood calendar uses the simulated moods.

The Stage 3 files have been rebuilt with these changes.

## 8. Testing the logic

### 8.1 Unit tests (37) and a parity check

`ai/tests.py` has 37 tests. They cover:
- every rule at its edges: mood 2 with 121 minutes fires R1; exactly 120 minutes doesn't; mood 3 doesn't;
- every guardrail;
- every part of learning;
- the prototype match.

The web simulator runs a JavaScript copy of the engine. `ai/parity_test.py` runs both versions on **12,023 cases** (every planner call from 180 simulated fortnights, plus random edge inputs and live-nudge checks) and they agree on all of them. This also caught one real difference: Python and JavaScript round halves differently, which could have moved a check-in time by 5 minutes. Both now use the same rounding.

### 8.2 Simulation

I couldn't test the learning on real students, so I simulated them. Each persona from Stage 1 has a written-down behaviour model in `ai/personas.json`: how much they use their phone, when they usually check in, how likely they are to accept each kind of suggestion, and which break ideas they like. I ran **500 simulated fortnights per persona, each one twice**: once with learning off and once with it on, over exactly the same days. That makes it a fair comparison. The results below are for days 6 to 14, with 95% intervals from 1,000 bootstrap resamples.

![Simulation results](../assets/stage4/simulation-results.png)

| Days 6 to 14 | Aanya | Rohan | Meher |
|---|---|---|---|
| Checked in that evening | 62% → 83% (**+20**, +19 to +22) | 54% → 55% (+1, could be 0) | 84% → 91% (**+7**, +6 to +7) |
| Started the break offered | 84% → 82% (−1, −2 to 0) | 38% → 43% (**+5**, +4 to +7) | 45% → 53% (**+8**, +6 to +10) |
| Break ideas actually done | 82% → 80% (**−2**, −3 to −1) | 45% → 50% (**+5**, +3 to +8) | 48% → 55% (**+7**, +5 to +8) |
| Pause card: chose a swap | 67% → 66% (0) | 36% → 36% (0) | 66% → 65% (−1, −1 to 0) |
| Gap between nudge and real check-in | 28 → 10 min | 21 → 19 min | 12 → 8 min |

What I take from this:
- **Learning helps most where the starting guesses fit badly.** Meher likes breathing, which isn't in the default top 3, and her breaks improved the most. Over six weeks the gap keeps growing (for break ideas done: Meher 45% vs 58%, Rohan 37% vs 49%).
- **When the guesses already fit, learning can only lose a little.** Aanya's defaults were already her favourites, so trying new ideas costs her about 2 points. Her check-in rate goes up 20 points, though, because the check-in moves to when she really checks in.
- **Learning can only go as fast as the person uses the app.** Rohan starts about one break a week. In 6 weeks his favourite idea (a walk) was shown about once on average and reached his top 3 in only 26% of runs. Asking "which breaks would you actually do?" at sign-up could fix this, and is something to test in Stage 5.
- **The pause card didn't change.** It always shows one movement idea, the breathing round and one rest idea, so learning only fine-tunes which movement and rest ideas appear.

### 8.3 Choosing the starting-guess strength

| Strength | Aanya | Rohan | Meher |
|---|---|---|---|
| 1 | −3.5 | +13.5 | +9.5 |
| 2 | −3.3 | +12.2 | +8.9 |
| 4 | −2.6 | +10.6 | +9.2 |
| **8** | **−1.2** | **+8.1** | **+7.9** |
| 16 | −0.7 | +5.2 | +4.6 |

*(Change in break ideas done over 6 weeks, learning on vs off, in percentage points, from 200 runs each.)*

I chose 8 because it keeps the cost for users like Aanya to about 1 point while Rohan and Meher still gain about 8. At 16, learning is too slow to matter within a school term.

## 9. What the simulation caught

These are real problems in my first versions. I wouldn't have found them just by reading the rules.

| | Problem | What I changed |
|---|---|---|
| 1 | Rohan's learning almost never switched on (only 47% of runs by day 14). The check-in went out at 9 pm, but he winds down after 11 | The first check-in is 2.5 h before the sleep goal. Learning now switches on in over 99% of runs, usually on day 6 |
| 2 | Learning made Aanya worse (break starts 84% → 78%): 3 or 4 data points were mostly noise | Added a starting guess the data has to outvote |
| 3 | Picking stretch on the pause card counted against water. Ideas lower on the card lost just because of where they sat | Learn only from the break screen, where each idea is ticked on its own |
| 4 | The personal heavy-day line went up to about 7 h for Aanya, so she would almost never get the short break | The line can only move down |
| 5 | Rohan's favourite idea was never shown, so it could never be learned | Added the "New idea" slot (explore vs exploit) |
| 6 | The new idea replaced a good one and got stuck: it only counted as tried if the break was started, and it made starting less likely | Made it an optional extra line on both break types, offered at most twice, with untried ideas taking turns |
| 7 | Checking in 25 minutes after the nudge counted as ignoring it, so the rest rule muted the check-in for 3 days | It counts as answered if the user checks in that evening |

## 10. Limits and ethics

- **The people are simulated.** Their behaviour numbers are my assumptions. They are written down in `ai/personas.json` so they can be questioned, but they aren't data.
- **The +0.8 mood insight is circular.** I assumed in the simulation that a break lifts next-day mood by 0.5 to 0.8 points, so the insight only shows that the insight code works. It isn't evidence that breaks help. That's also why the app words it as "a pattern, not proof".
- **Real users get bored, have bad weeks and delete apps.** Across 93 mental-health apps, a median of only 3.9% of users were still active after 15 days (Baumel et al., 2019). None of this is modelled.
- **What the simulation does show** is that the logic behaves sensibly: rules fire when they should, guardrails hold, and learning moves in the right direction. Whether MindPatch actually helps can only be shown with real people.
- **Ethics built into the logic:**
  - no data leaves the phone;
  - the journal is never read;
  - nothing is ever blocked;
  - no guilt wording;
  - the support card can't be learned away;
  - every suggestion explains itself.

## 11. Files and how to run them

| File | What it does |
|---|---|
| `ai/rules.json` | All thresholds, limits and wording, in one place |
| `ai/mindpatch_ai.py` | The engine: `build_plan()`, `live_nudge()`, `learn()` |
| `ai/engine.js` | The same engine in JavaScript, for the simulator |
| `ai/personas.json` | The simulated users' behaviour models (assumptions) |
| `ai/simulate.py` | Runs the 500-fortnight and 6-week simulations |
| `ai/tune_prior.py` | Tests five starting-guess strengths |
| `ai/tests.py` | 37 unit tests |
| `ai/parity_test.py` | Checks that Python and JavaScript agree on 12,023 cases |
| `ai/results/` | Every simulation output, including the earlier versions in `results/v1/` |
| `simulator/index.html` | The interactive simulator: one file that opens in any browser |
| `build_all.sh` | Rebuilds everything above in order (about 5 minutes) |

To run it: `cd ai && python3 tests.py && python3 simulate.py`. It needs Python 3.9 or newer, with no extra packages. The parity test also needs Node.js. The charts and boards need Playwright.

## 12. Reflection

The most useful part of this stage wasn't writing the rules. It was testing them. Each of the seven problems in section 9 looked fine on paper. Two of them would have made the app worse for the person it was meant to help (Rohan never getting a learned check-in time, and Aanya getting fewer of the breaks she likes). The biggest lesson was that **learning has a cost**. For someone whose defaults already fit, any trying-out is a small loss. So I made the starting guess hard to overturn, and I kept the trying-out small and optional. I also found out that building the logic properly is a good test of the design: it caught an overlap in my own prototype that I had looked at many times without noticing.

---

## References

*New in this stage. All others are listed in full in Stage 1.*

American Academy of Ophthalmology. (n.d.). *Nation's ophthalmologists offer tips for easing eye strain from too much screen time* [News release]. https://aao.org/newsroom/news-releases/detail/protect-your-eyes-in-home-office

Johnson, S., & Rosenfield, M. (2023). 20-20-20 rule: Are these numbers justified? *Optometry and Vision Science, 100*(1).

Sutton, R. S., & Barto, A. G. (2018). *Reinforcement learning: An introduction* (2nd ed.). MIT Press.

Talens-Estarelles, C., Cerviño, A., García-Lázaro, S., Fogelton, A., Sheppard, A., & Wolffsohn, J. S. (2023). The effects of breaks on digital eye strain, dry eye and binocular vision: Testing the 20-20-20 rule. *Contact Lens and Anterior Eye, 46*(2), 101744. https://doi.org/10.1016/j.clae.2022.101744

*Also cited here (full entries in Stage 1 and Stage 2):* Baumel et al. (2019); Common Sense Media (2023); Dibben et al. (2023); Emmons & McCullough (2003); Fogg (2009); Grüning et al. (2023); Hunt et al. (2018); Lally et al. (2010); Lambert et al. (2022); Mark (2023); Przybylski & Weinstein (2017); Silverman & Barasch (2023); Thaler & Sunstein (2008).
