# Stage 5: Test, reflect and iterate

![Testing](../assets/boards/s5-1-testing.png)

## How I tested
The brief asks for testing with 2 to 3 users. I didn't have testers, so I used expert methods that don't need them, and I say so clearly:

1. **Cognitive walkthroughs** (Wharton et al., 1994): each persona through 3 tasks, asking at every step whether they'd know what to do and whether they'd see it worked.
2. **Heuristic evaluation** against Nielsen's 10 heuristics, with severity 0 to 4.
3. **Automated accessibility audit** of all 13 screens: axe-core 4.10 (WCAG 2.2 AA) plus my own checks for 44 px tap targets and 12 px text (`tools/audit.py`).
4. **Engine tests and a 21-day simulation** of the AI.

These catch usability and access problems well, but not how real students feel. `testing/test-script.md` and `testing/feedback-form.md` (SUS plus 5 MindPatch questions) are ready for real users.

Full list of findings: [`testing/findings.md`](../testing/findings.md)

## Iteration 1 (v1.0 → v1.1): from the walkthroughs
![Iteration 1](../assets/boards/s5-2-iteration1.png)

- **W1** The "why" became a list, one reason per line with its rule tag.
- **W2** Content no longer scrolls under the clock.
- **W3** Checking in ticks the check-in habit.
- **W4** The helpline card is stacked with a full-width call button.
- **W5** The journal calendar uses real check-ins.
- **A1** (AI) The reminder now moves before the learned dip, so learned break times actually get used. This bug was invisible on screen and only showed up in the simulation.

## Iteration 2 (v1.1 → v1.2): from the audit and heuristics
![Iteration 2](../assets/boards/s5-3-iteration2.png)

| | v1.0 | v1.1 | v1.2 |
|--|--:|--:|--:|
| Accessibility errors (axe-core) | 47 | 47 | **0** |
| Tap targets under 44 px | 27 | 27 | **0** |
| Text under 12 px | 39 | 43 | **0** |

Also: "Not now" can be undone (Nielsen's user control and freedom), arrow keys move the mood slider a whole step, and the icon-only tips button has a label.

Every version still runs: add `?v=1.0`, `?v=1.1` or `?v=1.2` to the prototype link, so the before and after screenshots can be checked.

## Ethics and sustainability
![Ethics](../assets/boards/s5-4-ethics.png)

- **Privacy:** mood, journal and patterns stay on the phone; sharing is off by default; learning can be reset.
- **Wellbeing over engagement:** about a minute a day in the app, max 3 nudges, no feed, not therapy.
- **No dark patterns:** streaks nap, sunshine only goes up, no guilt words (tested), "Not now" as big as "Start".
- **Fairness and access:** manual entry without sync, gaming treated as social time, WCAG 2.2 AA.
- **Honest AI:** readable rules, every plan explains itself, simulated data always labelled.
- **Sustainability:** runs on the phone with no server; the whole app is about 250 KB.

## Reflection
The biggest surprise was that the soft pastel look I chose in Stage 1 was exactly what failed the audit: pale grey on cream looks calm but is hard to read. One step darker kept the feel and passed. The second lesson was to test the AI as a system over time, not just look at screens. The worst bug (A1) only appeared when I simulated three weeks. If I had more time, the next step is real testing with the script in `testing/`, especially to check that an anxious student like Zoya doesn't end up checking MindPatch as often as Snapchat.
