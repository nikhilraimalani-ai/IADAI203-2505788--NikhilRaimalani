# Stage 5: Testing and iteration

**What the brief asks for:** test the prototype with 2 to 3 users, collect feedback, and improve it through at least two iterations.

**What I did:** I had no testers, so I used three methods that don't need them, and I say so plainly instead of inventing feedback:
- an **automated accessibility audit**;
- an **expert heuristic evaluation**;
- **cognitive walkthroughs** with the three personas from Stage 1.

I ran all three twice and changed the prototype after each round (v1.0 → v1.1 → v1.2). A ready-to-run kit for testing with real users is in Appendix A.

![How I tested](../assets/stage5/testing-approach.png)

---

## 1. Why these methods

The usual way to test a prototype is to watch real users try it. I couldn't recruit any. The easy shortcut would have been to make up a few "tester quotes" and SUS scores, but those would be fiction presented as evidence, so I didn't. Instead I used three standard methods that find problems without users:

| Method | What it checks | Why it's trustworthy | What it can't tell me |
|---|---|---|---|
| Automated accessibility audit | Contrast, tap-target size, text size on all 15 screens | Measured by software (axe-core 4.10) and my own pixel checks, so the result doesn't depend on my opinion | Whether the app is pleasant or useful |
| Heuristic evaluation | Every screen against Nielsen's 10 usability heuristics, each problem rated 0 to 4 for severity | A standard expert-review method that finds a large share of usability problems at low cost (Nielsen, 1994) | One reviewer (me) misses things that several would find |
| Cognitive walkthrough | Whether each persona could finish 7 real tasks, step by step | Uses a fixed set of 4 questions per step (Wharton et al., 1994), so the result follows from the screens, not from my mood | Real people's surprises, feelings and habits |

**The honest limit:** these methods find problems in *how the app is built*. They can't show whether students would take the breaks, trust the AI or keep the app. That's what Appendix A is for.

---

## 2. Method 1: Automated accessibility audit

`tools/audit.py` opens the prototype and checks every screen:
- **Contrast:** axe-core 4.10 (the engine inside Chrome's Lighthouse), against WCAG 2.2 AA. That means 4.5:1 for normal text and 3:1 for large text.
- **Text on gradients and images**, which axe can't judge: my script hides the text, photographs the background behind it, and measures the text colour against those real pixels.
- **Tap targets:** every tappable area is measured against 44 × 44 pt (Apple's minimum) and 24 × 24 px (WCAG 2.2 AA).
- **Text size:** anything under 11 px.

![Accessibility audit](../assets/stage5/accessibility-audit.png)

| | v1.0 (round 1) | v1.1 (round 2) | v1.2 (final check) |
|---|---|---|---|
| Text below WCAG AA contrast | 36 | 6 | 0 |
| Tap targets under 44 × 44 pt | 16 of 76 | 0 of 83 | 0 of 85 |
| Tap targets under 24 × 24 px (WCAG AA) | 1 | 0 | 0 |
| Text under 11 px | 21 | 0 | 0 |

**Things I excluded, and why:**
- **Three pixel results were false alarms.** On "6h 20m" and "goal 5h" (screen 05) and the "3" countdown (07), the measuring box also caught a coloured ring. Checked against their actual solid backgrounds, they reach 16.1:1, 6.5:1 and 6.3:1.
- **The "Journal" title on screen 10** is dimmed on purpose behind the pop-up sheet. It isn't active content at that moment, so WCAG doesn't count it.
- **The disabled button on screen 03** (2.2:1 in v1.0) is exempt from WCAG contrast, but I fixed it anyway (N3), because a button you can't read is still a problem.

**What this round showed about Stage 3:** my Stage 3 write-up said every text pair met AA and every button met 44 pt. The audit found **36 contrast failures and 16 small tap targets**. I had only checked my colour palette pairs, not the colours the screens actually used. That's exactly why testing matters. The Stage 3 doc has been corrected.

---

## 3. Method 2: Heuristic evaluation

Severity scale (Nielsen, 1994):
- **0:** not a problem
- **1:** cosmetic
- **2:** minor
- **3:** major, important to fix
- **4:** catastrophe

F1 to F17 come from round 1, on v1.0. N1 to N4 come from round 2, on v1.1.

![Heuristic findings](../assets/stage5/heuristic-findings.png)

| ID | Screen | Heuristic | Severity | What was wrong | What changed | Fixed in |
|---|---|---|---|---|---|---|
| F1 | 02 | H1, H4 | 3 | Home showed tonight's plan and a 4 pm mood before the evening check-in, while its own card said “Log your mood and I'll plan tonight's breaks”. It also contradicted the Stage 4 logic, which only plans after the check-in. | Home now shows the after-check-in state: checked in at 9:41 pm, mood from that check-in, and all three plan items. | v1.1 |
| F2 | 08, 09 | H1 | 3 | There was no way to say which break ideas you actually did, but the Stage 4 learning (L1) depends on exactly that. | The reward sheet asks “What did you do? It helps me pick better ideas”, with one tick per idea. | v1.1 |
| F3 | 10, 11 | H6 + WCAG 1.4.1 | 3 | Mood was shown by colour alone in the journal (5 coloured circles) and in the month calendar, with no labels or legend. | Each journal circle has a face. The calendar has a 1 to 5 legend. | v1.1 |
| F4 | 14 | H3 | 3 | Nowhere to set a deadline, a social budget or a cut-off, although the plan uses all three (“IA due Friday”, rule R11). Rohan couldn't set his cut-off at all. | Me has a “Your week” list: study blocks, sleep goal, quiet hours, deadlines, social budget, cut-off. | v1.1 |
| F5 | 12 | H3 + ethics | 3 | “Phone outside the bedroom” appeared in Aanya's habits without her agreeing to it. | It's now a suggestion with the reason (“Late nights: 3 of the last 5”) and Add / Not now. | v1.1 |
| F6 | 14 | H1, H3 | 2 | No way to see or reset what MindPatch has learned about you. | Added “What MindPatch has learned · Reset” to Me. | v1.1 |
| F7 | 07 | H1, H5 | 2 | The pause card's countdown (“3”) wasn't explained, and the first option was highlighted, so it looked pre-selected. | Labelled “3-sec pause”. All three options now look the same. | v1.2 |
| F8 | 06 | H4 | 2 | The quiet-hours line said “no nudges … in study blocks”, but the pause card does appear in focus blocks. | Now says “No notifications”, which is what the guardrail (G1) actually covers. | v1.2 |
| F9 | 12 | H2 | 2 | The weekly insight sounded like a proven effect and didn't say how little data it rests on. | Added “4 days vs 6 days · a pattern, not proof”. | v1.2 |
| F10 | 13 | H4 | 2 | “Close MindPatch”: iPhone apps shouldn't close themselves (Apple Human Interface Guidelines). | Renamed “Done for tonight”. | v1.2 |
| F11 | 04 | H1, H10 | 2 | The note box didn't say whether the AI reads your note (it doesn't). | “Only you see notes. The plan uses your mood and tags, never this text.” | v1.2 |
| F12 | 06 | H7 | 2 | The AI produces a group-chat digest suggestion (R9), but it appeared on no screen, so Meher could never turn it on. | Shown on the plan screen as a suggestion for tomorrow, with Not now / Turn on. | v1.2 |
| F13 | 06 → 07 | H2 | 1 | Tapping Start on the focus block jumped straight to the pause card, with no hint of why. | The pause card now says “You opened Instagram during your focus block”. | v1.2 |
| F14 | 12 | H6 | 1 | The garden's 14 dots had no legend for done, rest and today. | Caption: “Blue is today. Dashed is a rest day”. | v1.2 |
| F15 | 08 | H1 | 1 | The break screen said “Breathe in…” before the break had started. | Now says “Ready when you are” until you tap Start. | v1.2 |
| F16 | 03 | H8 | 1 | Two ways to choose a mood (slider and faces) are shown apart. | Not changed: they update each other, the faces are the quick path and the slider is for fine-tuning. To check with real users. | won't fix |
| F17 | 06 | H1 | 1 | After “Not now” there's no message saying whether the app will ask again. | Not changed in the prototype (it would need a new state). Noted for the real build: a short “Okay, not tonight” toast. | noted |
| N1 | 03 | WCAG 1.4.3 | 2 | Round-2 audit: iteration 1's fix for the grey mood-scale labels had silently matched nothing on screen 03. My change log said it was done. | Fixed properly. Iteration 2's script stops if any change doesn't match exactly once. | v1.2 |
| N2 | 14 | H2 | 2 | Iteration 1 shortened the helpline button to just “14416”, which loses the verb, so it isn't obvious it calls. | Back to “Call 14416”. | v1.2 |
| N3 | 03 | H1 | 1 | The disabled Next button gave no reason and was hard to read (2.2:1). | Now says “Pick a face to continue”, readable at 5.2:1. | v1.2 |
| N4 | 14 | H1 | 1 | “What MindPatch has learned” leads to a screen that isn't in the prototype. | Prototype limit. The web simulator from Stage 4 shows exactly this view. | noted |

**Not fixed, on purpose:**
- **F16:** the two mood inputs update each other. Only real users can tell me if that's confusing.
- **F17:** fixing it needs a new screen state. It's noted for the real build.
- **N4:** a prototype limit. The Stage 4 web simulator shows that view.

---

## 4. Method 3: Cognitive walkthroughs

Each task comes from a persona's goal in Stage 1. At every step I asked the four walkthrough questions (Wharton et al., 1994):
1. Will the persona try to do the right thing?
2. Will they notice the control is there?
3. Will they connect the control to what they want?
4. Will they see that it worked?

If any step fails, the task is "blocked".

![Persona walkthroughs](../assets/stage5/persona-walkthroughs.png)

| | Persona | Task | v1.0 | v1.1 | v1.2 | Notes |
|---|---|---|---|---|---|---|
| W1 | Aanya | Answer the 9:41 pm check-in and get tonight's plan | completes | completes | completes | Five taps from the lock screen. “Step 1 of 2” and “Step 2 of 2” show progress. |
| W2 | Aanya | Take the break and tell the app which ideas she did | **blocked** | completes | completes | Round 1: no control existed (F2). Round 2: “What did you do?” on the reward sheet. |
| W3 | Aanya | Change the IA deadline the plan is using | **blocked** | completes | completes | Round 1: the plan mentions the IA, but no screen lets you change it (F4). |
| W4 | Rohan | Set a 1 am cut-off for gaming nights | **blocked** | completes | completes | Round 1: no cut-off setting anywhere (F4), so rule R11 could never start. |
| W5 | Rohan | Skip tonight's break without being nagged | completes | completes | completes | “Not now” works. No message says whether it will ask again (F17, noted). |
| W6 | Meher | Check that her parents can't see her journal or screen time | completes | completes | completes | “Share a weekly summary: Off”, “Private” on journal entries. Re-checked after iteration 1 moved rows on the Me screen. |
| W7 | Meher | Stop group chats buzzing during homework | **blocked** | **blocked** | completes | The AI made the digest suggestion (R9) but no screen showed it (F12). Fixed in iteration 2. |

**Two of the blocked tasks, step by step (round 1, v1.0):**

*W4, Rohan sets a 1 am cut-off.*
1. Rohan's goal is to keep gaming but stop at an agreed time (Stage 1). He opens MindPatch.
2. Q1 (will he try?): yes, the Stage 2 flow promised a cut-off.
3. He looks for it on Plan: there's no cut-off there. He tries Me: study blocks, sleep goal and quiet hours only.
4. **Q2 (will he notice the control?): no, there isn't one.** Blocked.

The AI already had a rule for cut-offs (R11), but no screen ever let a user set one.

*W7, Meher stops group chats buzzing during homework.*
1. Her goal is to calm the checking (Stage 1).
2. The planner does produce a digest suggestion for her (rule R9, 80+ pickups and a study block tomorrow), but in v1.0 and v1.1 it appears on no screen.
3. **Q2: no.** Blocked in both rounds.

Iteration 2 added it to the plan screen as "Tomorrow: get group chats together at 7 and 8 pm only?", with Not now / Turn on.

**What the walkthroughs taught me:** every blocked task was a gap between the AI and the screens. Stage 4 gave the AI rules for cut-offs, digests and learning from ticks, but the Stage 3 screens gave users no way to set, see or answer them. I only spotted this because I built the AI logic properly first.

---

## 5. Stage 1's success measures

Stage 1 set three success measures for this stage. Here is what my methods can and can't say about each:

| Measure (Stage 1) | What I could check | Result |
|---|---|---|
| A mood check-in takes under 10 seconds | **Keystroke-level model** (Card et al., 1980). From the notification it takes 3 decisions and 3 taps: open the notification, pick a face, tap Next. Each one is a mental step (1.35 s) + moving to the target (1.1 s) + the tap (0.2 s) | **About 8 seconds.** This is a rough estimate: the model was built for desktop users and assumes no hesitation |
| At least 2 of 3 testers understand *why* the planner suggested a break | Can't be measured without testers. What I can show: every plan has a "Why this plan?" box that names the inputs and the rule in plain words (Stage 4), and walkthrough W1 passes | **Not measured.** Question 1 in the Appendix A test kit asks exactly this |
| No tester feels guilty or judged | I scanned all 1,157 words on the 15 screens for blame or guilt language ("too much", "wasted", "addict", "should", "failed", "streak", "over your goal"…) | **1 hit:** "1h 20m over your goal" (screen 05). Kept: it's a plain fact and the screen follows it straight away with "No stress. Long study days happen." Whether it *feels* judging is for real users to say |

---

## 6. The two iterations

### Iteration 1 (v1.0 → v1.1): all 5 major problems and the audit failures

All 33 changes are in `iter1.py`, each one an exact text replacement that names the finding it fixes:
- **Home (F1):** shows the after-check-in state: "Checked in at 9:41 pm", mood from that check-in, and all three plan items, exactly as the engine plans them.
- **Reward sheet (F2):** "What did you do? It helps me pick better ideas", with one tick per idea. This is what Stage 4's learning (L1) needs.
- **Journal (F3):** faces on the mood circles and a 1 to 5 legend on the calendar, so mood never depends on colour alone.
- **Me (F4, F6):** a "Your week" list with deadlines, social budget and cut-off; "What MindPatch has learned · Reset"; and the helpline moved to the top.
- **Garden (F5):** "Phone outside the bedroom" became a suggestion with its reason and Add / Not now.
- **Accessibility (A1 to A6, T1 to T4, S1):** tab labels, grey-on-beige labels, locked badges, the journal placeholder, gradient text, every tap target to 44 pt, and calendar numbers to 11 px.

### Round 2 found four new problems

- **N1, a fix that never happened.** My script logged "mood-scale labels fixed", but its search pattern didn't match screen 03's markup, so nothing changed. Only re-running the audit caught it. From then on, the iteration-2 script stops if any change doesn't match exactly once.
- **N2, a problem I caused.** To fit the helpline at the top of Me, I shortened its button to "14416", which loses the verb.
- **N3 and N4,** two smaller ones (table above).

### Iteration 2 (v1.1 → v1.2): the minor problems and the round-2 findings

All 22 changes are in `iter2.py`:
- **Plan:** shows the digest suggestion (F12), and the quiet-hours line now says "No notifications", which matches guardrail G1 (F8).
- **Pause card:** no pre-selected option; the countdown is labelled "3-sec pause" and the card says why it appeared (F7, F13).
- **Garden:** the insight now says "4 days vs 6 days · a pattern, not proof" (F9), and the dots have a legend (F14).
- **Wording:** "Close MindPatch" → "Done for tonight" (F10); "Breathe in…" → "Ready when you are" until the break starts (F15); the note says the AI never reads it (F11).
- **Round-2 findings:** N1, N2 and N3 fixed.

**After v1.2:**
- the audit finds **0 contrast failures, 0 small tap targets and no text under 11 px**;
- all 7 walkthrough tasks can be completed.

![Before and after, 1](../assets/stage5/before-after-1.png)
![Before and after, 2](../assets/stage5/before-after-2.png)

---

## 7. Effects on earlier stages

- **Stage 3:** the prototype files (PPTX for Canva, clickable PDF, PNGs, animation) were rebuilt from v1.2. The incorrect claim about AA contrast and 44-pt targets is corrected in its doc.
- **Stage 4:** the digest suggestion (R9) is now visible on the plan screen, so the worked example no longer says "not drawn in the prototype". The engine's output for Aanya's evening is unchanged, so the prototype still matches it exactly.

---

## 8. Reflection

The most useful thing about doing two rounds was that **round 2 checked round 1**. Without it I would have submitted:
- a fix that never happened (N1);
- a helpline button I had made worse (N2).

Both would have looked "done" in my change log. I also learned that I had trusted my own Stage 3 claims about accessibility without measuring them. The audit showed 36 contrast failures I had described as passing.

The biggest limit is still the missing real users. These methods can show that a student *can* do each task. They can't show that a student *would*. If I had one more week, I would run the Appendix A test with five students. Nielsen (2000) suggests five users find most of the usability problems in a design. The first two things I'd want to learn:
1. Do students trust "Why this plan?"
2. Do they actually tick the "What did you do?" chips, given that the learning depends on them?

---

## Appendix A: Real-user test kit (ready to run)

**Who:** 5 students aged 15 to 19, ideally one like each persona. Get consent, and a parent's consent for anyone under 18. No names are recorded.

**Setup:** the clickable PDF or the Canva prototype on a phone. 20 minutes. Think-aloud: "Say what you're looking for and what you expect to happen."

**Tasks** (the same as the walkthroughs, so the results can be compared):
1. You've just got this notification at 9:41 pm. Check in and find tonight's plan.
2. Take the break, then tell the app what you actually did.
3. Your IA deadline moved to Monday. Change it.
4. Set a cut-off so you stop gaming at 1 am.
5. Skip tonight's break.
6. Make sure nobody else can see your journal.
7. Stop group chats buzzing during tomorrow's homework time.

**For each task, record:** completed / completed with help / not completed; time taken; where they hesitated; anything they said.

**After the tasks:** the System Usability Scale (Brooke, 1996), 10 statements rated 1 (strongly disagree) to 5 (strongly agree):
1. I think that I would like to use this system frequently.
2. I found the system unnecessarily complex.
3. I thought the system was easy to use.
4. I think that I would need the support of a technical person to be able to use this system.
5. I found the various functions in this system were well integrated.
6. I thought there was too much inconsistency in this system.
7. I would imagine that most people would learn to use this system very quickly.
8. I found the system very cumbersome to use.
9. I felt very confident using the system.
10. I needed to learn a lot of things before I could get going with this system.

**Scoring:**
- For odd-numbered items, the score is the answer minus 1.
- For even-numbered items, the score is 5 minus the answer.
- Add all ten scores and multiply by 2.5, giving 0 to 100. Around 68 is average (Sauro, 2011).

**Three extra questions for MindPatch:**
- "Did 'Why this plan?' make you trust the plan more, less, or no difference?"
- "Would you tick 'What did you do?' every night?"
- "Was anything preachy?"

---

## Files (all in the `testing/` folder)

| File | What it is |
|---|---|
| `tools/audit.py` | The accessibility audit (axe-core + pixel contrast + tap targets + text size) |
| `tools/render.py` | Renders every screen of a version to PNG |
| `results/audit-v1.0.json`, `-v1.1.json`, `-v1.2.json` | Raw audit results for each version |
| `results/findings.json`, `findings.py` | Every finding and walkthrough. The boards and these tables are generated from it |
| `iter1.py`, `iter2.py` | Every change, as exact replacements tied to finding IDs |
| `screens-v1.0.html`, `-v1.1.html`, `-v1.2.html` | The three versions of the prototype |
| `screens/v1.0`, `v1.1`, `v1.2` | PNG renders of all 15 screens in each version |

## References

Apple. (n.d.). *Human interface guidelines: Accessibility*. https://developer.apple.com/design/human-interface-guidelines/accessibility

Apple. (n.d.). *Technical Q&A QA1561: How do I programmatically quit my iOS application?* https://developer.apple.com/library/archive/qa/qa1561/_index.html

Brooke, J. (1996). SUS: A "quick and dirty" usability scale. In P. W. Jordan, B. Thomas, B. A. Weerdmeester, & I. L. McClelland (Eds.), *Usability evaluation in industry* (pp. 189–194). Taylor & Francis.

Card, S. K., Moran, T. P., & Newell, A. (1980). The keystroke-level model for user performance time with interactive systems. *Communications of the ACM, 23*(7), 396–410.

Deque Systems. (2024). *axe-core* (Version 4.10) [Computer software]. https://github.com/dequelabs/axe-core

Nielsen, J. (1994). Heuristic evaluation. In J. Nielsen & R. L. Mack (Eds.), *Usability inspection methods* (pp. 25–62). Wiley.

Nielsen, J. (2000). *Why you only need to test with 5 users*. Nielsen Norman Group. https://www.nngroup.com/articles/why-you-only-need-to-test-with-5-users/

Sauro, J. (2011). *A practical guide to the System Usability Scale: Background, benchmarks & best practices*. Measuring Usability LLC.

W3C. (2023). *Web Content Accessibility Guidelines (WCAG) 2.2*. https://www.w3.org/TR/WCAG22/

Wharton, C., Rieman, J., Lewis, C., & Polson, P. (1994). The cognitive walkthrough method: A practitioner's guide. In J. Nielsen & R. L. Mack (Eds.), *Usability inspection methods* (pp. 105–140). Wiley.
