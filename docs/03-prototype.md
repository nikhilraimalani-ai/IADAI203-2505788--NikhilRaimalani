# Stage 3: High-fidelity prototype

This stage turns the ten low-fi wireframes from Stage 2 into a clickable, high-fidelity prototype. It covers all five compulsory features, the pop-ups and nudges we planned, and two simulated notifications.

![All 15 screens](../assets/stage3/all-screens.png)

## 1. What the prototype is

| Item | Detail |
|---|---|
| Tool | Canva (presentation imported from our `.pptx` file, each slide is one phone screen) |
| Frame | iPhone 15, 393 × 852 points |
| Screens | 15 in total: 13 app screens, plus a start screen and a lock screen for the notifications |
| Links | 63 tappable hotspots that jump between screens |
| Animation | Breathing break loop (GIF and MP4), plus Canva page transitions |
| Backup | A clickable PDF with the same 63 links, for anyone who can't open Canva |

The brief asks for 6 to 8 screens. We have more because the five features and the full "Notice → Pause → Replace → Reflect" loop could not be shown properly in 8 screens without cramming. The core path a marker needs to see is 8 screens long (see section 5), and the rest are supporting screens.

### Why Canva and not Figma

We started in Figma (the Stage 2 wireframes are still there). On the free Starter plan a file can only have 3 pages, and our Figma tool access hit its monthly limit halfway through building the hi-fi screens. So we built every screen to exact sizes first, exported them as an editable PowerPoint file and imported that into Canva. Every text box, shape and icon is still a separate, editable layer in Canva, not a flat picture.

## 2. Design system

### Colour ("Dusk" palette from the Stage 1 mood board)

| Token | Hex | Used for |
|---|---|---|
| Background | #FAF6EE | Warm off-white app background, easier on the eyes at night than pure white |
| Surface | #FFFFFF | Cards |
| Text | #1C1F3B | Headings and body text |
| Muted text | #585C78 | Secondary text |
| Primary | #4547B8 | Main buttons, selected tab, links |
| Primary soft | #ECECFC | Secondary buttons, AI chips |
| Sage / ink | #E4F0E6 / #2D6A4F | Garden, habits, success |
| Apricot / ink | #FCEBDD / #9C4A1F | Journal, warnings, helpline card |
| Sky / ink | #E5EFF8 / #255480 | Screen time, privacy notes |
| Mood 1 to 5 | #CBC6E6, #B9CDEB, #BFE0CF, #D6E8B8, #F4D58D | Mood slider and mood calendar |

We deliberately kept red out of the app. Going over a screen-time goal is shown in apricot with the words "No stress", because Stage 1 found that guilt makes people quit wellness apps (Baumel et al., 2019).

### Type

- **DM Sans** for everything in the interface: 28 px bold page titles, 20 px section titles, 15 px body, 12 px labels.
- **Lora italic** only inside the journal, so writing feels personal and different from the rest of the app.

### Components

Cards (20 px corners, soft shadow), primary and secondary buttons (52 px tall), chips, a 5-point mood slider, list rows with checkboxes, a bottom sheet (used for the journal pop-up, the pause card and the reward), toasts, notification banners and a five-tab bar (Today, Plan, Journal, Garden, Me).

## 3. The five compulsory features

| Feature | Screens | What the user does |
|---|---|---|
| Mood logging | 03, 04, 11 | Taps one of five faces or drags the slider, picks optional tags (Stressed, Tired...) and a short note. Mood colours then fill the journal calendar. |
| Screen-time input dashboard | 05 | Sees today's total against their own goal, an hourly chart (late night highlighted) and a category breakdown. Can switch from "Synced" to "Enter manually" for people who don't want to share phone data. |
| AI-generated detox planner | 06, 07 | Gets tonight's plan built from mood + screen time + calendar, with a "Why this plan?" box that explains the rule in plain words. Every suggestion has "Not now". |
| Gratitude journal | 10, 11 | A pop-up sheet asks for up to three small good things. Saved entries show date, mood colour and a "Private" tag. |
| Habit tracker with rewards | 09, 12 | Finishing a break grows a leaf on the plant. Habits show counts like "7 of 14" instead of streaks, and badges unlock for milestones. |

## 4. Interactions, pop-ups and notifications

| Brief asks for | Where it is |
|---|---|
| Mood slider | Screen 04: the thumb sits on "Low", the face and colour change with the choice |
| Journaling pop-up | Screen 10: slides up as a bottom sheet after a break, with Cancel and Save |
| AI nudges | Screen 07: pause card before opening Instagram during a focus block, with three swaps and an honest "Open Instagram anyway" |
| Simulated notification: breathing break | Screen 01: "5-minute breathing break? You've been on screens for 50 minutes straight." |
| Simulated notification: check-in | Screen 01: "Quick check-in? It takes 10 seconds" |
| Tech-free walk / break suggestion | Screens 06 and 08: 20-minute phone-free break with three things to do |
| Animation | Breathing circle grows and shrinks with "Breathe in… / Breathe out…" (`prototype/MindPatch-breathing-break.gif`) |
| Feedback after an action | Toast on screen 11: "Saved privately on this phone" |
| Learning made visible | Screen 08: an optional 4th line, "Look out of a window", tagged "New idea" (see Stage 4) |

Two design choices came straight from the research:

1. **The pause card always has a way out.** Grüning et al. (2023) found the one sec app worked best because users could still choose to continue. A pause you can't skip just gets the app deleted.
2. **"Missed a day? The plant rests. It never dies."** Lally et al. (2010) found one missed day doesn't break habit forming, and Silverman and Barasch (2023) found broken streaks make people give up. So the garden counts "12 of 14", not a streak that resets to zero.

## 5. User flow (how to click through it)

**Main path (8 screens):**
Lock screen notification → Mood logger → Mood logged → Screen time → AI Detox Planner → Breathing break → Reward → Journal pop-up

**Other routes:**
- Lock screen "breathing break" notification goes straight to the break.
- Planner → "Start" on the IA focus block shows the pause card (nudge).
- Reward → "See my garden" opens the habit tracker.
- Home → Tip of the day → "Done for tonight" loops back to the lock screen, which ends the session the way a real one would: by putting the phone down.
- The tab bar works on every main screen.

The full link list is in `assets/stage3/link-map.md`.

## 6. Accessibility check

| Check | Result |
|---|---|
| Text contrast (WCAG AA needs 4.5:1) | **Corrected in Stage 5.** I first only checked my palette pairs. An automated audit of the real screens found 36 failures in v1.0 (tab labels 3.3:1, grey on beige 4.3:1 and others). v1.2 has 0 |
| Tap targets | **Corrected in Stage 5.** v1.0 had 16 targets under 44 pt (chips 36, small buttons 40, journal Cancel 20). v1.2: all 85 are 44 pt or more |
| Colour is never the only signal | Mood faces have a number and a word, habits use ticks, tabs have labels. **Stage 5 found two exceptions** (journal mood circles and calendar) and fixed them in v1.2 |
| Emoji | Always next to text, never the only label |
| Reading level | Short sentences, no clinical words, no blame ("No stress. Long study days happen.") |
| Crisis support | Screen 14 links to Tele MANAS (14416), India's free 24/7 mental health helpline, and says clearly that MindPatch isn't therapy |
| Privacy | Journal stays on the phone, screen time shows totals per category only, weekly summary is off by default |

## 7. What changed from the wireframes

| Low-fi (Stage 2) | Hi-fi (Stage 3) | Why |
|---|---|---|
| No notifications shown | New lock screen (01) with the two simulated notifications | The brief asks for them, and the loop starts with a nudge from outside the app |
| Mood logger was one screen | Split into "choose" (03) and "logged" (04) | Shows the slider and face actually changing, instead of describing it |
| Break timer and reward were one screen | Split into the break (08) and a reward sheet (09) | The reward lands harder as its own moment, and links on to the journal |
| Journal was one screen | Pop-up sheet (10) + journal list with a mood calendar (11) | The brief asks for a journaling pop-up; the calendar makes the mood colour tags useful |
| Garden showed "12 of 14" | Home says 11, the garden says 12 after the break | Shows the reward from this session actually counting |
| Onboarding screen (week & privacy) | Moved into Me / Settings & privacy (14) | Onboarding happens once; settings are what a returning user needs. Same data, same defaults |
| No crisis support | Tele MANAS 14416 card on screen 14 | A wellness app for teenagers should say where real help is |
| Grey boxes, placeholder icons | Dusk palette, DM Sans, real icons, illustrations | Hi-fi stage |

## 8. Files in this stage

| File | What it is |
|---|---|
| `prototype/MindPatch-Stage3-Prototype.pptx` | Import this into Canva |
| `prototype/MindPatch-Stage3-Prototype-clickable.pdf` | Backup clickable prototype |
| `prototype/MindPatch-breathing-break.gif` / `.mp4` | Breathing animation for screen 08 |
| `assets/stage3/screens/` | All 15 screens as PNG (2x) |
| `assets/stage3/all-screens.png` | Overview of every screen |
| `assets/stage3/link-map.md` | Every hotspot and where it goes |

## References

Baumel, A., Muench, F., Edan, S., & Kane, J. M. (2019). Objective user engagement with mental health apps: Systematic search and panel-based usage analysis. *Journal of Medical Internet Research, 21*(9), e14567.

Grüning, D. J., Riedel, F., & Lorenz-Spreen, P. (2023). Directing smartphone use through the self-nudge app one sec. *Proceedings of the National Academy of Sciences, 120*(8), e2213114120.

Lally, P., van Jaarsveld, C. H. M., Potts, H. W. W., & Wardle, J. (2010). How are habits formed: Modelling habit formation in the real world. *European Journal of Social Psychology, 40*(6), 998–1009.

Silverman, J., & Barasch, A. (2023). On or off track: How (broken) streaks affect consumer decisions. *Journal of Consumer Research, 49*(6), 1095–1117.

W3C. (2023). *Web Content Accessibility Guidelines (WCAG) 2.2*. https://www.w3.org/TR/WCAG22/

## Update after Stage 4

When I built the AI logic in Stage 4, I ran the planner on Aanya's simulated fortnight and made the prototype show its real output. This changed a few things:

- The focus block is now 10:05 to 10:45 pm (40 min). Before, it ran to 10:55 pm and overlapped the 10:45 pm wind-down.
- The garden numbers (12 of 14, 7 breaks, 13 check-ins, the rest days) and the weekly insight (+0.8 the day after a break) now come from the simulation. They are no longer invented.
- The badge changed from "14 breaks" to "5 breaks", because Aanya only took 7 breaks in the fortnight.
- The break screen gained an optional "New idea" line.

## Update after Stage 5 (testing)

Testing found real problems in this prototype, and v1.0 above has been changed to **v1.2**. Every file in `prototype/` is rebuilt from v1.2. The biggest changes:
- Home shows the after-check-in state.
- The reward sheet asks which ideas you did.
- Mood is never shown by colour alone.
- Me has deadlines, social budget, cut-off and "what MindPatch has learned".
- The habit idea is suggested, not added.
- The digest suggestion appears on the plan.
- Every tap target is 44 pt and every text pair passes AA.

The details, with before-and-after images, are in `docs/05-testing-and-iteration.md`.
