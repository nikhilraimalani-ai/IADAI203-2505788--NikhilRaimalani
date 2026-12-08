# Stage 2: Ideation and Flow Sketching

**Goal of this stage (from the brief):** brainstorm the layout and flow of MindPatch using creative techniques like SCAMPER and mind mapping, then sketch low-fidelity wireframes for at least six core screens. The flow should be easy to navigate, low in cognitive load and calm to look at.

**What I started from (Stage 1):** the root cause I found was that *at the moment of stress, the easiest option is the phone, and no tool offers an easier, better one.* I also had seven design principles (nudge never nag; every prompt comes with an action; small and specific; timing over totals; progress pauses, never breaks; the app should make you use it less; private by default). Every idea below was checked against them.

---

## 1. The core concept: the MindPatch loop

Before generating features, I needed one idea that holds the whole app together. Stage 1 showed that social apps work on a loop (the Hook Model: trigger, action, variable reward, investment). Instead of fighting that loop with blockers, I designed a **healthier loop that runs at the same moments**:

| Step | What happens | Why (Stage 1 evidence) |
|------|-------------|------------------------|
| **1. Notice** | A 10-second mood check-in, plus screen-time data synced in the background | Self-monitoring alone reduced anxiety and FOMO (Hunt et al., 2018); self-reports of screen time are unreliable (Odgers & Jensen, 2020) |
| **2. Pause** | At risky moments (late night, study blocks, low mood), a short pause card appears before a chosen app opens | Friction plus an easy way out reduced app openings; a message alone did not (Grüning et al., 2023) |
| **3. Replace** | The pause card offers 2-3 small alternatives: a 5-minute stretch, water, a breathing round, or "open anyway" | Fogg: tiny actions need little motivation. Every prompt must come with an action |
| **4. Reflect** | One gratitude line or a weekly insight, then the app tells you you're done | Gratitude writing supports wellbeing (Emmons & McCullough, 2003); an app with an end point avoids becoming another hook |

Each of the five required features fits into one step of this loop: mood logging and screen time (Notice), the AI planner and pause card (Pause and Replace), the gratitude journal (Reflect) and the habit tracker, which shows progress across the whole loop.

---

## 2. Mind map

I mapped everything MindPatch could do around the four loop steps, plus two supporting branches (Plan and Grow). The full map is in `assets/stage2/concept-loop-mind-map.png`.

- **Notice:** emoji mood slider, feeling tags, colour-coded mood calendar, synced screen time, a "when" timeline (not just totals), a category budget (social ≈ 30 min)
- **Pause:** pause card before chosen apps, quiet hours, notification digest (batching group chats), one-tap "not now"
- **Replace:** break menu (stretch, water, breathing, walk, call a friend), focus block timer, wind-down routine
- **Reflect:** three good things, a mood-to-phone weekly insight, "you're done for today" end screen
- **Plan (the AI):** reads mood + screen time + timetable, suggests up to 3 actions with a "Why this?" line, learns the best time to nudge
- **Grow:** a plant that grows and rests, "12 of the last 14 days" progress, badges for behaviours, weekly goal

---

## 3. SCAMPER

I applied SCAMPER to the apps I evaluated in Stage 1 (Headspace, Forest, Reflectly, one sec, Digital Wellbeing) and to the persona problems.

| SCAMPER | Prompt | Idea | Persona it helps | Kept? |
|---------|--------|------|-----------------|-------|
| **S**ubstitute | What can replace Forest's withering tree? | A plant that **rests** on a missed day instead of dying. Progress pauses, never resets | Rohan (quit apps after broken streaks) | ✅ |
| **C**ombine | What if mood, screen time and timetable were one input? | The **AI Detox Planner**: three data sources, one suggestion | All | ✅ core feature |
| **C**ombine | What if one sec's pause also offered something to do? | The **pause card**: a 5-second pause *plus* 2-3 quick alternatives | Aanya, Meher | ✅ |
| **A**dapt | What can we adapt from WhatsApp's mute and email digests? | **Notification digest**: group chats arrive together at set times during study blocks | Meher | ✅ (as a planner suggestion) |
| **A**dapt | Can a study technique become a break? | Use the 20-20-20 eye rule and short focus blocks as ready-made breaks | Aanya | ✅ |
| **M**odify / Minify | How small can the mood log be? | **One swipe** on an emoji slider; tags and a note are optional | All | ✅ |
| **M**odify / Magnify | What should be bigger? | Make the **moment of choice** bigger: "Open Instagram" and "5-min stretch" shown side by side, same size | Aanya | ✅ |
| **P**ut to other use | What else can the timetable do? | Study blocks become **quiet hours**: no nudges while you're working | Meher | ✅ |
| **P**ut to other use | Can Rohan's gaming friends help? | **Squad wind-down**: friends agree on a shared cut-off time, private to the group | Rohan | 🟡 future idea (needs social features and consent) |
| **E**liminate | What should be removed? | No feed, no leaderboard, no red warning numbers, no paywall on core features | All | ✅ |
| **R**everse | What if the app wanted you to leave? | A **"You're done for today"** end screen after the evening check-in | All | ✅ |
| **R**everse | What if a streak counted good days, not consecutive ones? | **"12 of the last 14 days"** instead of a streak number | Rohan | ✅ |
| **R**everse | What if limits came from the student, not parents? | **Self-set limits**, with an optional weekly summary that *she* chooses to share | Meher | ✅ self-set limits; sharing is a future idea |

---

## 4. Choosing the ideas

I listed 16 ideas from the mind map and SCAMPER and scored each from 1 to 3 against four criteria:
- **Evidence:** is it supported by Stage 1 research?
- **Persona fit:** how many personas does it help?
- **Effort to use:** is it under 1 minute? (3 = very low effort)
- **Ethics:** is it low risk for privacy, guilt and dependence?

The full matrix is in `assets/stage2/idea-selection.png`. One extra rule: **any idea scoring 1 on ethics was rejected, whatever its total.** That's why the hard blocker (7) is out while squad wind-down (6) is only postponed.

| Idea | Evidence | Fit | Effort | Ethics | Total /12 | Decision |
|------|:-:|:-:|:-:|:-:|:-:|------|
| 10-second mood slider | 3 | 3 | 3 | 3 | **12** | Build |
| AI Detox Planner with "Why this?" | 3 | 3 | 3 | 3 | **12** | Build |
| Pause card with alternatives | 3 | 3 | 3 | 2 | **11** | Build |
| Plant that rests + "12 of 14 days" | 3 | 3 | 3 | 3 | **12** | Build |
| Quiet hours from timetable | 3 | 3 | 3 | 3 | **12** | Build |
| Synced screen time + "when" timeline | 3 | 3 | 3 | 2 | **11** | Build |
| Three good things journal | 3 | 2 | 3 | 3 | **11** | Build |
| Daily tip linked to your own data | 2 | 3 | 3 | 3 | **11** | Build |
| "You're done for today" end screen | 2 | 3 | 3 | 3 | **11** | Build |
| Social media budget (≈30 min) | 3 | 2 | 3 | 3 | **11** | Build (inside dashboard) |
| Notification digest | 2 | 2 | 3 | 3 | **10** | Build (as a planner suggestion) |
| Squad wind-down | 1 | 1 | 2 | 2 | 6 | Later |
| Parent dashboard | 1 | 1 | 2 | 1 | 5 | Reject: conflicts with Meher's privacy need |
| Hard app blocker | 2 | 1 | 3 | 1 | 7 | Reject: users switch blockers off (Stage 1); nudge, never nag |
| Public leaderboard | 1 | 1 | 2 | 1 | 5 | Reject: comparison adds stress |
| AI chat "therapist" | 1 | 2 | 2 | 1 | 6 | Reject: unsafe without professional oversight; MindPatch points to real people instead |

---

## 5. Information architecture

```
Onboarding (first time only)
  goals → timetable & sleep time → quiet hours → privacy & data consent
Home (Today)
├── Mood check-in ─────────────► Mood Logger
├── Screen today ──────────────► Screen-Time Dashboard
├── Tonight's plan ────────────► AI Detox Planner ──► Break timer ──► Reward
├── One good thing ────────────► Gratitude Journal
├── Calm garden ───────────────► Habit Tracker & Rewards
└── Tip of the day ────────────► Wellness Tip ──► "Done for today"
Pause card (pop-up, can appear over any app at risky moments)
Bottom nav: Today · Plan · Journal · Garden · Me
```

**Navigation rules**
- At most **two taps** from Home to any feature.
- Bottom nav on the five main sections. Step screens (logging, break timer) hide it so the user can focus.
- **One primary action per screen**, placed in the thumb zone at the bottom.
- Step screens show a back arrow and a step count ("1 of 2").

---

## 6. User flows

Flow diagrams are in `assets/stage2/architecture-user-flows.png`.

**Main flow: evening check-in (about 60 seconds)**
Notification "Quick check-in?" → Home → Mood Logger (swipe + tags) → Screen-Time Dashboard (synced, confirm) → AI Planner shows tonight's plan with "Why this?" → Start break → Break timer → Reward (plant grows a leaf) → optional journal line → "You're done for today"

**Aanya: the 7:20 pm "just checking" moment**
Opens Instagram during an IA study block → pause card: "You're in a study block. Take 5 instead?" → picks "5-min stretch" → short timer → back to IA. *If she chooses "open anyway", the app lets her, logs it without judgement and doesn't ask again for 30 minutes.*

**Rohan: the 1:30 am "one more match"**
Earlier that evening he set a 1:00 am cut-off in the planner → at 12:45 a gentle heads-up: "15 min to your cut-off" → at 1:00 the pause card offers a wind-down → next morning, the weekly insight shows he slept longer on cut-off nights. *No streak is lost if he games late; that day just "rests".*

**Meher: constant checking during homework**
Timetable says 6-9 pm is homework → quiet hours turn on and group chats are batched into a digest at 7:00 and 8:00 → when she opens Snapchat anyway, the pause card offers "25-min focus, then check everything" → her settings and data stay private.

---

## 7. How users enter data, see suggestions and track progress

| Question from the brief | Design decision | Why |
|-------------------------|-----------------|-----|
| **How do users input data?** | Mood: one swipe on a 5-point emoji slider, optional tags and a note. Screen time: synced from the phone by default; manual steppers as a backup. Timetable: entered once in onboarding | Under 10 seconds a day; self-reports are unreliable (Odgers & Jensen, 2020); app retention is very low when effort is high (Baumel et al., 2019) |
| **How do users view suggestions?** | A timeline of at most 3 suggestions on the Planner screen, each with a "Why this?" line and two buttons: Start / Not now | Transparency builds trust; a small number avoids overload |
| **How do users track progress?** | The plant (grows with each completed action, rests on missed days), "12 of the last 14 days", a weekly goal bar, behaviour badges and one weekly insight | Reachable rewards; no broken-streak messages (Silverman & Barasch, 2023; Lally et al., 2010) |

---

## 8. Transitions, pop-ups and nudges

**Transitions**
- Slide-up sheets for step screens (mood, break), gentle fades between main tabs, no bounces or flashes.
- The breathing circle on the break timer expands over 4 seconds and contracts over 4 seconds, which sets the pace for breathing.

**Pop-up rules**
- **One pop-up per session maximum.** Pop-ups never stack.
- Every pop-up has a clear exit ("Not now"), shown at the same size as the main action.

**Nudge plan**

| Nudge | Trigger (data) | When it's allowed | Copy (draft) | Actions |
|-------|---------------|-------------------|--------------|---------|
| Evening check-in | Daily, at the time the user usually opens the app in the evening | Not in quiet hours | "Quick check-in? It takes 10 seconds 🌙" | Check in / Later |
| Low mood + high screen time | Mood ≤ 2 and screen time > 2 h | After the check-in | "Rough day. A 20-min phone-free break might help more than another scroll." | Start break / Not today |
| Pause card | User opens a chosen app during a study block or after 11 pm | Max once per 30 min | "You're in a study block. Take 5 instead?" | 5-min stretch / Breathe / Open anyway |
| Wind-down | 60 min before sleep goal, and screen time > 5 h today | Once per night | "Wind-down in 15 min. Phone on charger outside your room?" | Set it / Skip tonight |
| Positive reinforcement | Mood ≥ 4 and a break was completed | Right after the break | "Nice. That's 12 of the last 14 days." | Write 1 good thing / Done |
| Support card (safety) | Mood ≤ 2 for 3 days in a row | Next check-in | "It's been a heavy few days. Talking to someone you trust can really help." | See who to talk to / Not now |

**Nudge rules (applied to all):**
- Every nudge offers an action. There are no plain reminders.
- No nudges during quiet hours.
- At most 3 nudges a day.
- If a nudge type is ignored 3 times in a row, it's sent less often.

---

## 9. Low-fidelity wireframes

Ten screens, sketched in greyscale in Figma (page "Stage 2 · Low-fi wireframes") and exported to `assets/stage2/wireframes-lowfi.png`. The numbered red notes on each screen explain the design decisions.

| # | Screen | Key elements | Main decision |
|---|--------|-------------|---------------|
| 0 | Onboarding: timetable & privacy | Study blocks, sleep goal, quiet hours, data consent toggles | Quiet hours are set from day one; consent is explicit |
| 1 | Home / Today | Greeting, check-in card, 4 shortcut tiles, tonight's plan, tip | One main action: check in |
| 2 | Mood Logger | Emoji face, 1-5 slider, feeling tags, optional note | Under 10 seconds; colour reacts to the mood |
| 3 | Screen-Time Dashboard | Total vs goal ring, **"when" timeline strip**, category bars with a social budget, sync/manual toggle | Shows *when* phone use happens, not only how much |
| 4 | AI Detox Planner | "Why this plan?" box, timeline of up to 3 suggestions, Start / Not now | Explains the reasoning; caps suggestions at 3 |
| 5 | Pause card (pop-up) | Context line, 2-3 alternatives, "Open anyway" at equal size | Friction plus choice, never a block |
| 6 | Break timer + reward | Breathing circle, countdown, 3 steps; reward sheet | Immediate small reward |
| 7 | Gratitude Journal | Three lines, rotating prompt, mood colour, private lock, past entries | Personal and quick |
| 8 | Habit Tracker & Rewards | Plant, "12 of 14 days", day dots with rest days, checklist, weekly goal, badges | Progress pauses, never breaks |
| 9 | Daily Tip + "done for today" | Tip linked to the user's data, reason it helps, end card | The app tells you to stop using it |

---

## 10. Reflection on this stage

- **What changed my thinking:** at first my ideas were mostly *features*. Grouping them into the Notice → Pause → Replace → Reflect loop made it obvious which ones mattered. Anything that didn't fit a step of the loop (like a meditation library) got cut.
- **Hardest trade-off:** the pause card. It is the most evidence-backed idea, but it is also the most intrusive. I kept it but limited it: it only appears in contexts the student chooses, at most once every 30 minutes, and "Open anyway" is always the same size as the other options.
- **Ideas I'd like to add later:** squad wind-down for Rohan and an opt-in weekly summary that Meher could share with her parents. Both need careful consent design, so I left them out of the first prototype.

## References
All references are listed in full in Stage 1 (`docs/01-empathize-and-define.md`). New in this stage:

Emmons, R. A., & McCullough, M. E. (2003). Counting blessings versus burdens: An experimental investigation of gratitude and subjective well-being in daily life. *Journal of Personality and Social Psychology, 84*(2), 377–389.
