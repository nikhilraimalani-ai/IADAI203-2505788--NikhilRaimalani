# Stage 3: Prototype and build

![Screens](../assets/boards/s3-1-screens.png)

## Two versions of the same prototype
1. **Working web prototype** (main one): https://nikhilraimalani-ai.github.io/IADAI203-2505788--NikhilRaimalani/app/
   Plain HTML, CSS and JavaScript, no build step. On a laptop it shows the phone in the middle, a "jump to screen" panel on the left and a live view of the AI's rules on the right. On a phone it fills the screen.
2. **Canva clickable prototype**: https://canva.link/u123hn1nrk9a6ih, 20 slides with 81 tap hotspots made from the same screens (`prototype/MindPatch-Prototype-v1.2.pptx` imported into Canva).
3. **Figma**: https://www.figma.com/design/DGN0vjQD26KqY3yikwkkU8/MindPatch---Digital-Detox-and-Wellness-Planner?node-id=12-216 has every final screen and all stage boards.

I built it in code rather than only linking pictures so the brief's interactions actually work: the slider animates, the AI really plans, the timer counts down, the journal saves and habits tick.

## The five features
| # | Feature | What it does |
|---|---------|--------------|
| 1 | Mood logging | Emoji-style slider where Patch's face and colour change as you drag, plus optional tags. Mood is shown by face, word and colour, never colour alone. |
| 2 | Screen-time dashboard | "Synced" (simulated Digital Wellbeing data) or "Enter manually" with +/- steppers. Goal ring, hourly bars, time by app type, social budget. |
| 3 | AI detox planner | Up to 3 items with times, break ideas, a "New idea" to try, and a "Why this plan?" list of the rules that fired. See Stage 4. |
| 4 | Gratitude journal | A rotating prompt, lined paper, a mood colour, a sticker, a 2-week colour calendar. Private. |
| 5 | Habit tracker with rewards | Week dots, streaks that nap, goals per week, 6 badges, "sunshine" that grows Patch through 5 levels and unlocks gear. |

Plus: lock-screen notifications, a breathing break timer, a reward screen, daily tips with the research behind each one, "What Patch learned", and settings with quiet hours, data controls and the Tele MANAS helpline.

## Interactions
![Interactions](../assets/boards/s3-2-interactions.png)

- Animated mood slider: eyes, brows, mouth, cheeks and sprout move smoothly; Patch bobs and blinks.
- Simulated notifications ("5-minute breathing break?", "Take a tech-free walk?") slide down, but only if the engine's guardrails allow them.
- Journal and habit pop-ups: toasts, bottom sheets, confetti on rewards.
- The breathing circle grows and shrinks on a 4-second rhythm with "Breathe in… out" cues.
- Respects "reduce motion".

## Colour and accessibility
Lavender and pastel blue for planning, peach for gratitude, mint for growth, butter for rewards, no warning red. After Stage 5 the prototype has 0 axe-core errors (WCAG 2.2 AA), every tap target is at least 44 px and all text is at least 12 px.
