# Stage 4: AI logic simulation

![Flowchart](../assets/boards/s4-1-flowchart.png)

## Why rules and not a machine learning model
The brief asks for simulated logic, not a trained model. Rules also suit a wellness app: every suggestion can be explained in one sentence, the behaviour can be tested, and safety limits are easy to guarantee. The "learning" is counting patterns in the student's own log, which is enough to personalise after 5 days.

## Inputs
Mood (1 to 5), screen time (total, social, by type), time of day, and routine (study block, bedtime, deadlines). These are the four inputs the brief lists.

## Rules
![Rules](../assets/boards/s4-2-rules.png)

| ID | When | Then |
|----|------|------|
| S1 | Mood ≤ 2 on 3 check-ins in a row | Support card first (Tele MANAS 14416, someone you trust) |
| R1 | Mood < 3 and screen > 2 h (**the brief's rule**) | 20-min phone-free break with 3 ideas |
| R2 | Mood ≥ 3 and screen > goal (4 h) | 10-min break |
| R3 | Mood ≥ 4 and screen ≤ goal | Praise, no break |
| R4 | Social > budget (60 min) | 5-second pause before social apps |
| R5 | Mood < 3 | Write one good thing |
| R6 | Study time left or deadline ≤ 3 days | 25-min focus block |
| R7 | Every evening | Phone on the charger 30 min before bed |

**Guardrails:** G1 quiet hours and study blocks, G2 max 3 notifications a day, G3 max 3 plan items, G4 "Not now" on everything and no guilt words, G5 a nudge ignored 3 times rests for 2 days, G6 the support card always comes first and learning can't remove it.

## Learning after 5 days
![Learning](../assets/boards/s4-3-learning.png)

| ID | What it learns | How |
|----|----------------|-----|
| L1 | Which break ideas you actually do | Score = (times done + starting guess × 4) ÷ (times shown + 4). One untried "New idea" is added each time so the list never gets stuck. |
| L2 | When your energy dips | Median of the times you reported feeling low; breaks go 15 min before it. |
| L3 | When to remind you | Reminder moves to 30 min before the dip (or 10 min before your usual check-in). |
| L4 | Your hardest day | A weekday averaging at least 0.8 below your normal mood, seen at least twice, gets a 5-min longer break. |

## Simulation (Google Sheets style log)
`ai/simulate.js` plays out 21 evenings for Aanya. Each night the engine plans using only the days before it, and a simple model of her habits (she likes walks and water, rarely does breathing exercises) decides what she does. The full log is in `ai/sim/behaviour-log.xlsx` and opens in Google Sheets. **All of it is simulated, not real data.**

What it shows:
- Days 1 to 5: no learning, breaks around 9:55 pm, after her 9 pm dip.
- Day 6: learning switches on, the reminder moves to 8:30 pm and breaks land around 8:50 pm.
- The top idea moves from stretching (starting guess) to water, then walking by day 10.
- Day 15: two low Sundays have been seen, so Sunday breaks become 25 minutes.

## Contextual nudges
`liveNudge()` decides if a notification may be sent: not in quiet hours or a study block, not more than 3 a day, and not a nudge you've ignored 3 times in a row. Examples: "5-minute breathing break? You've been on screens for 50 minutes straight." and "The sun's out. Take a tech-free walk?"

## Tests
`node ai/tests.js` runs 18 tests: the brief's rule and its edges, every guardrail, learning switching on at day 5, the walk becoming the favourite, the reminder moving before the dip, Sundays being spotted only after two of them, and a scan of every message for guilt words. All pass.

## Future integrations
- **Sentiment analysis** of journal entries on the phone itself, opt-in only, to spot a low week earlier.
- **Wearables** (sleep, heart rate) to time breaks better than self-reports, optional.
- **Calendar sync** for exam dates and timetables, so focus blocks and gentle days happen automatically.

AI is being explored for positive mental health more widely (Thakkar et al., 2024), but these features would need clear consent and must stay optional.
