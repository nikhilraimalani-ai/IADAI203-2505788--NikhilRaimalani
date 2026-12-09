# Testing findings

**Methods:** cognitive walkthroughs with the three personas (Wharton et al., 1994), heuristic evaluation against Nielsen's 10 heuristics (Nielsen, 1994), an automated accessibility audit of all 13 screens (axe-core 4.10, WCAG 2.2 AA, plus checks for 44 px tap targets and 12 px text), and 18 engine tests. No real users yet: see `test-script.md`.

Severity uses Nielsen's scale: 1 cosmetic, 2 minor, 3 major.

| ID | Found by | Sev | Where | Problem | Fix | Version |
|----|----------|-----|-------|---------|-----|---------|
| W1 | Walkthrough (Aanya) | 3 | Plan | The "why" was one long run-on sentence, hard to read when tired | Bullet list, one reason per line, tagged with its rule | 1.1 |
| W2 | Walkthrough | 2 | Long screens | Content scrolled under the status bar | Cream fade behind the status bar | 1.1 |
| W3 | Walkthrough | 2 | Habits | Checking in didn't tick the "Evening check-in" habit | Auto-ticks and adds to the streak | 1.1 |
| W4 | Walkthrough (Zoya) | 3 | You | Helpline card cramped; button competed with text | Stacked card, full-width call button | 1.1 |
| W5 | Walkthrough | 1 | Journal | Calendar colours didn't match the mood history | Built from real check-ins | 1.1 |
| A1 | 21-day simulation | 3 | AI | Dip learned at 9 pm but check-in at 9:40, so learned timing was never used | Reminder moves 30 min before the dip (L3) | 1.1 |
| H1 | axe-core | 3 | All | 47 contrast failures (greys 4.06:1, orange 3.8:1, white on green 3.4:1) | Darker greys (5.75:1), orange (5.5:1), green (5.35:1) | 1.2 |
| H2 | Audit script | 2 | Mood, journal, screen, habits | 27 tap targets under 44 px | All 44 px or more | 1.2 |
| H3 | Audit script | 2 | Nav, badges, calendar | 39 bits of text under 12 px | 12 px minimum | 1.2 |
| H4 | Heuristic 3 (user control) | 2 | Plan | "Not now" couldn't be undone | "Bring it back" / "Undo" | 1.2 |
| H5 | Keyboard check | 2 | Mood | Arrow keys moved the slider by 0.01 | Arrows move one whole mood | 1.2 |
| H6 | axe-core (critical) | 3 | Tips | Icon-only back button had no name | aria-label "Previous tip" | 1.2 |

**Audit totals** (re-run with `python3 tools/audit.py "?v=1.0"` etc.)

| Version | Accessibility errors | Tap targets < 44 px | Text < 12 px |
|---------|---------------------:|--------------------:|-------------:|
| 1.0 | 47 | 27 | 39 |
| 1.1 | 47 | 27 | 43 |
| 1.2 | 0 | 0 | 0 |

v1.1 had more small text than v1.0 because iteration 1 added the rule tags in the "why" list at 11.5 px. Iteration 2 fixed it.

All three versions open from the same prototype: add `?v=1.0`, `?v=1.1` or `?v=1.2` to the link.
