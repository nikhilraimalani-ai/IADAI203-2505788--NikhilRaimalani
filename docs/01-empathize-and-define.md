# Stage 1: Empathize and Define

**Project:** MindPatch, a digital detox and wellness planner for students
**Stage goal (from the brief):** understand how academic stress, screen fatigue and digital addiction affect students; turn that into personas and empathy maps; study existing wellness apps; and use behavioural science to decide how the app should influence behaviour.

---

## 1. What I wanted to find out

I didn't want to start from "phones are bad, let's make an app that blocks them". Before designing anything, I wrote down four questions to answer:

1. **How big is the problem for students, and is it relevant in India?**
2. **Why does it happen?** What actually pulls a student back to the phone when they're trying to study or sleep?
3. **What does the evidence say really helps?** Which interventions have been tested, and how well did they work?
4. **What do existing apps get right and wrong**, and why do so many people stop using them?

## 2. How I did the research

| Step | What I did |
|------|-----------|
| Sources | WHO and OECD reports, the NCERT national survey, peer-reviewed papers found through PubMed/PMC, Google Scholar and journal websites, and the App Store listings for each app I evaluated |
| What counted | Studies on adolescents or young adults; large surveys, systematic reviews and randomised controlled trials (RCTs) ranked above single small studies. I checked each statistic against the original source or the publisher's page, not only a news summary |
| What I watched for | Correlation vs causation. Many screen-time studies only show that two things happen together, so I looked specifically for experiments where people changed their phone use and the researchers measured what happened |
| User voice | Public feedback from real users: teen discussions in the Common Sense Media report and app store reviews (Section 7) |

---

## 3. Findings: how big is the problem?

**It is common and getting worse.** WHO Europe's HBSC study surveyed almost 280,000 young people aged 11, 13 and 15 in 44 countries. Problematic social media use rose from 7% in 2018 to 11% in 2022, and girls reported it more than boys (13% vs 9%). In the same study, 12% of adolescents were at risk of problematic gaming, with boys far more affected (16% vs 7%).

**Phones get into school time too.** In PISA 2022, 65% of 15-year-olds across OECD countries said they were distracted by using digital devices in at least some maths lessons. Students who were distracted by classmates' devices scored 15 points lower in maths.

**The phone asks for attention all day.** Common Sense Media tracked the actual phones of 203 students aged 11-17 for a week. Half of them received 237 or more notifications a day, and the median student picked up their phone 51 times a day (one student did so 498 times).

**India:**
- NCERT's national mental health survey of over 3.79 lakh students (Classes 6-12, 36 states and UTs) found that **81% said studies, exams and results cause them anxiety**. School-life satisfaction dropped from 81% in middle school to 68% in Classes 9-12. Most students also said they had no one to share their feelings with.
- Saleem and Jan (2024) surveyed 1,392 Indian adolescents and young adults. They found depression symptoms in 37.9%, anxiety in 33.3% and high stress in 43.7%, and these were linked to higher screen time.
- A meta-analysis of Indian college students found about 20% at risk of internet addiction using the standard cut-off, and about 41% at a lower cut-off (Joseph et al., 2021).

> **What this means for MindPatch:** this is not a niche problem. For Indian students in particular, the phone sits on top of a lot of academic stress. The app has to deal with **stress and phone use together**, not only screen time.

---

## 4. Findings: why does it happen?

I grouped the causes into four "pulls".

**Pull 1: The phone interrupts, and we interrupt ourselves.** Gloria Mark (UC Irvine) has measured how long people stay on one screen for about 20 years. It fell from about 2.5 minutes in 2004 to **47 seconds** by 2020. It can take around 25 minutes to fully refocus after switching away from a task. About half of these interruptions are self-interruptions: nobody pinged us, we just reached for the phone. *So blocking notifications alone won't fix it.*

**Pull 2: Apps are designed to keep us there.** Nir Eyal's Hook Model describes how habit-forming products work: a **trigger** (a notification), an **action** (opening the app), a **variable reward** (you never know what the feed will show) and **investment** (posting or following, which brings you back). Over time the trigger moves from external, like a notification, to internal, like boredom or stress. *Students are up against a product built to beat their willpower.*

**Pull 3: Night use eats sleep.** A systematic review for the Scottish Government found that **phone use around bedtime** was linked to less sleep, more than total phone time across the day. Social media in particular hurt sleep quality. Pressure to keep chatting with friends was linked to worse bedtime habits. A later review found that sleep partly *explains* the link between device use and mental health. One surprising point: simply telling teens to stop using the phone an hour before bed did not make them sleep earlier. *So the app needs to replace the habit with something, not just say "stop".*

**Pull 4: Stress, then escape, then guilt.** NCERT's data shows that the biggest source of stress is studies and exams. Students then use the phone to take a break from that stress. Scrolling gives quick relief but leaves the work unfinished, which brings guilt and more stress. My personas (Section 8) show this loop clearly.

---

## 5. Findings: the counter-evidence (screen time isn't simply "bad")

This part changed my design the most.

- **Moderate use is fine.** Przybylski and Weinstein (2017) studied over 120,000 English adolescents. Wellbeing actually *rose* with moderate screen use and only dropped after a point (the "Goldilocks" effect). Even heavy use explained 1% of wellbeing or less, about a third of the positive effect of a good night's sleep or eating breakfast.
- **The effects are small and the measurements are weak.** In Odgers and Jensen's (2020) review, time online usually explained **under 0.5%** of the variance in teen mental health. Students' own estimates of their screen time correlated only about r = .20 with what their phones actually recorded.
- **Zero use isn't the answer either.** In PISA 2022, 19% of students who used devices for no leisure at all felt anxious when their device wasn't near them, compared with under 15% of moderate users.

> **What this means for MindPatch:** the app should **not** chase a "perfect number of hours" or shame people for a total. It should focus on *when* and *how* the phone is used (late at night, during study, when stressed) and on *how the student feels*. Screen time should be read automatically where possible, because self-reports are unreliable.

---

## 6. Findings: what actually works

| Study | Design | Result | Design lesson |
|------|--------|--------|---------------|
| **Hunt et al. (2018)**, Univ. of Pennsylvania | RCT, 143 students, 3 weeks: limit Facebook, Instagram and Snapchat to 10 min each per day vs normal use | Significantly less loneliness and depression in the limited group. *Both* groups had less anxiety and FOMO, which the authors put down to simply tracking their use | **Limits work, and self-monitoring helps on its own.** A small, specific target (30 min/day total) is enough |
| **Lambert et al. (2022)**, Univ. of Bath | RCT, 154 adults, 1-week break from social media | Better wellbeing, and less depression and anxiety, after one week. Instagram use dropped from 222 to 10 min/week | **Short, time-boxed breaks** are realistic and still help |
| **Grüning et al. (2023)**, *PNAS*, the "one sec" app | Field study of a self-nudge app: when you try to open a chosen app, a pop-up adds a short wait plus a message, and lets you choose not to open it | The **option to dismiss** had the strongest effect. The time delay also helped. **The reflection message alone did nothing.** The app reports 57% fewer app openings on average | **Give a moment of friction and an easy way out.** A motivational message by itself is not enough |
| **Yang et al. (2018)**, Headspace RCT | 88 medical students, 10-20 min of guided meditation daily for 30 days | Less perceived stress | **Short guided breaks** reduce stress |
| **Lahtinen et al. (2023)** | 4-week RCT of a mindfulness app with 561 university students and staff | Only small drops in stress and depression (d = .16); 28% dropped out | Benefits are real but small, and **keeping people using the app** is the hard part |

---

## 7. What real users say (published user voices)

I couldn't run my own survey, so I used two sources of real user feedback that are already public. That way the personas are based on what real students and app users have actually said, not on my guesses.

**A. Teens talking about their own phones (Common Sense Media, 2023).** The report combined phone tracking data with discussions with teens on its Youth Advisory Council. Key points:
- Teens described their phones as fun but also *a lot of work*, and said they have become more aware of how apps try to pull them in.
- Many said they build their own defences, such as muting chats or turning notifications off. *So students already want control; they need better tools, not lectures.*
- One 11th grader said TikTok is perfect for when you have 10 free minutes. *Short gaps in the day are exactly when scrolling starts.*
- Social media, YouTube and gaming were the most common uses during the school day, often to switch off from a stressful day.

**B. App store and review-site feedback on the apps I evaluated.** I read reviews on the Apple App Store (India and other regions), Trustpilot and independent review sites, and grouped the recurring complaints:

| App | What users like | What users complain about | Design lesson |
|-----|----------------|---------------------------|---------------|
| Forest | The tree motivates them; some like that leaving the app makes it wither | Coins are slow to earn; one reviewer called reaching the 120-minute tree "impossible" without a break | Rewards must be reachable in normal study sessions (25-45 min) |
| Reflectly | Easy to start; "feels like someone checks up on me" | Prompts repeat; one user accidentally paid for a yearly plan and felt it was too much for a simple app | Keep prompts varied; don't lock core features |
| Headspace | Calm, friendly, good for beginners | Free version is very limited; complaints about being charged after a "free trial"; some dislike the instructors' tone | Core features free; let users pick the voice and tone |

> **What this means for MindPatch:** users want to feel in control, rewards that are actually reachable, and no surprise costs or guilt. These points feed directly into the personas below.

---

## 8. Synthesis: from research to insights

I wrote each finding on a sticky note and grouped them (affinity mapping). Seven insights came out:

| # | Insight | Evidence | So MindPatch should… |
|---|---------|----------|----------------------|
| 1 | Students don't need to quit their phones. They need to stop the *bad* moments: late nights, study time, stress-scrolling | Goldilocks study; bedtime-use review | Target timing and context, not total hours |
| 2 | Stress is often what starts the scroll | NCERT 81%; Hook Model internal triggers | Ask about mood first, and treat the phone as part of a stress problem |
| 3 | Willpower loses to app design | Hook Model; 237 notifications a day; half of interruptions are self-made | Add a small moment of friction plus a better option, at the right time |
| 4 | Messages alone don't change behaviour | one sec: the reflection message had no effect | Every nudge must offer a concrete action ("20-min walk"), not a lecture |
| 5 | Small, specific limits and short breaks work | Hunt 2018; Lambert 2022 | Suggest bite-sized breaks and a social media "budget", not a full detox |
| 6 | People leave wellness apps fast | 3.9% of users remain after 15 days (Baumel 2019) | Keep the app very light: under a minute a day, and no guilt that pushes people away |
| 7 | Seeing your own pattern helps | Hunt 2018: both groups improved just by tracking | Show a simple weekly link between mood and phone use |

---

## 9. Behavioural science: how the app should change behaviour

| Concept | What it says | How I'll use it in MindPatch |
|---------|-------------|------------------------------|
| **Nudge** (Thaler & Sunstein, 2008) | Change how choices are presented so people pick the better option, *without* banning options | No hard blocking. Default suggestions (e.g. "wind-down at 10:45") that the user can always skip |
| **Fogg Behaviour Model: B = MAP** | A behaviour happens when motivation, ability and a prompt come together. If the behaviour is very easy, little motivation is needed | Make each action tiny (log mood in 10 seconds, a 5-minute break). Send prompts only when the user is free and likely to act |
| **Hook Model** (Eyal, 2014) | Trigger, action, variable reward, investment | I'll use the trigger and investment steps to build good habits, but **leave out the variable reward**. No feed, no random rewards: every session has a clear end |
| **Habit formation** (Lally et al., 2010) | 96 people took **66 days on average** (range 18-254) for a new daily habit to become automatic. **Missing one day made no real difference** | The program is built around weeks, not days. A missed day "pauses" progress and never resets it |
| **Broken streaks** (Silverman & Barasch, 2023) | In seven studies, highlighting a *broken* streak lowered people's later engagement, compared with highlighting an intact one | Never show "streak lost: 0 days". Show what was achieved instead ("12 of the last 14 days") |
| **Positive reinforcement** | Rewarding a behaviour makes it more likely to happen again. The reward should come right after the action | An instant small reward after a break (a plant grows a leaf) and a weekly summary of progress. No punishment |
| **Retention problem** (Baumel et al., 2019) | Across 93 mental health apps, a median of only 3.9% of users were still active after 15 days, and 3.3% after 30 days | Design for "light use", not "time in app". The app's job is to send you *off* the phone |

---

## 10. Existing app evaluation

I tested Headspace, Forest and Reflectly (named in the brief) and added two more that target phone use directly: **one sec** and the phone's built-in tools (**Android Digital Wellbeing / iOS Screen Time**).

| | **Headspace** | **Forest** | **Reflectly** | **one sec** | **Digital Wellbeing / Screen Time** |
|---|---|---|---|---|---|
| **Main purpose** | Guided meditation, sleep and focus audio | Focus timer: a tree grows while you stay off your phone | AI-prompted journaling and mood tracking | Adds a pause before you open apps you choose | Built-in usage statistics, app timers and bedtime mode |
| **Engagement method** | Daily reminders, courses and progress | Visual reward (your forest), coins, real trees planted, competing with friends | Daily prompts, quotes, mood graphs | Friction plus the choice to back out | Usage reports and limits |
| **Behaviour model** | Prompt, then easy action (Fogg) | Positive reward and loss aversion (the tree withers) | Self-reflection and personalised prompts | Nudge with friction (one of the few tested in a peer-reviewed field study) | Self-monitoring |
| **Evidence** | Several RCTs; benefits are real but often small | Little formal research | Little formal research | Peer-reviewed field study (*PNAS*, 2023) | Little research on the tools themselves |
| **Cost (India)** | Free download, but almost everything is behind the subscription (₹159/month or ₹1,499/year on the App Store) | Free with in-app purchases (paid app on iOS) | Free basic version; premium around $9.99/month or $59.99/year | Free basic; paid premium | Free, built in |
| **What students like** | Calm visuals, short sessions | The tree is cute and motivating; you can focus with friends | Feels personal, easy to start | Works without much willpower | Already on the phone |
| **Limitations for students** | Too much to choose from; no link to phone habits; expensive for students | **The tree dies if you leave the app**, which feels like punishment; only covers focus time; coins are slow to earn | Journal only, no link to screen use; reviewers mention repeated prompts and the cost | Only adds friction; no mood or stress support | Shows numbers but no guidance; easy to ignore or turn off |
| **I'll take** | The calm look; short guided breaks | Growth as a visual metaphor for progress | A quick daily prompt; mood graphs | Friction plus an easy way out | Real usage data (synced) |
| **I'll avoid** | A huge content library | Punishing failure | Paywalling core features | Friction without support | Numbers without meaning |

**The gap:** none of these apps connects **how I feel + how I use my phone + my study timetable** and then suggests one small, well-timed action. MindPatch is designed to fill that gap.

---

## 11. Personas

The three personas below are **composites**: each one combines patterns from the statistics in Sections 3-6 and the real user feedback in Section 7. They are not real people.

### Persona 1: Aanya Mehta, "the stress scroller"
16 · IBDP Year 1 · Ahmedabad · lives with parents and a younger brother

> *"I open my phone to check one message and suddenly it's 40 minutes later and I feel worse."*

- **Phone:** about 6.5 h on school days. Instagram and YouTube Shorts in 5-10 minute bursts while studying. 2-3 group chats always buzzing.
- **Day:** school 8:00-3:30, tuition until 6:30, then IA work. Scrolls in bed and usually sleeps around 12:30.
- **Goals:** finish work before 11, sleep before midnight, stop feeling behind.
- **Frustrations:** Screen Time just shows a scary number. App blockers feel like being punished, so she turns them off. She deletes Instagram before exams and reinstalls it a week later.
- **Motivated by:** visible progress, feeling in control, her friends doing it too.
- **MindPatch must:** catch the stress moment, suggest a real break, and protect her sleep.

### Persona 2: Rohan Iyer, "the social gamer"
19 · first-year B.Tech · hostel, Pune

> *"Gaming is how I talk to my friends. I don't want to quit. I just want to stop being exhausted."*

- **Phone:** about 8 h a day, 3 h of it gaming with friends from 10 pm to 2 am.
- **Day:** lectures and labs, skips breakfast because he wakes up late.
- **Goals:** keep gaming with his friends but get 7 h of sleep and stop falling asleep in class.
- **Frustrations:** wellness apps feel preachy and "made for someone else". He has broken streaks before and then stopped using the app.
- **Motivated by:** respect for his choices, data about himself, and small challenges.
- **MindPatch must:** respect gaming as social time, help him set a cut-off, and never guilt-trip him.

### Persona 3: Meher Shah, "the anxious checker"
15 · Class 10 (CBSE board year) · Surat · shares study time with a strict tuition timetable

> *"If I don't reply quickly, I feel like I'm missing something. Then I can't focus on maths."*

- **Phone:** about 4.5 h a day, but she picks it up more than 100 times. Mostly WhatsApp and Snapchat streaks.
- **Day:** school, two tuitions, homework until 10. Her parents check her phone use and worry about her board exams.
- **Goals:** do well in the boards without losing her friends. Feel less jumpy.
- **Frustrations:** she can't stop checking. Her parents' rules feel unfair. Being told to "just put it away" doesn't work.
- **Motivated by:** reassurance, privacy, and small wins she controls herself.
- **MindPatch must:** reduce the urge to check (not just total time), keep her data private from others, and help her calm down before studying.

### Empathy maps

| | **Aanya** | **Rohan** | **Meher** |
|---|---|---|---|
| **Says** | "Just one more video." "I'm so behind on my IA." | "It's how I unwind." "I'll sleep after this match." | "One sec, I need to reply." "I'll study after this." |
| **Thinks** | "Everyone else is coping better than me." | "I'm in control, I just need more sleep." | "If I miss something, I'll be left out." |
| **Does** | Picks up the phone every 10-15 min while studying. Deletes and reinstalls apps | Games until 2 am. Snoozes alarms. Skips breakfast | Checks the phone more than 100 times a day. Keeps up Snapchat streaks. Hides the phone from her parents |
| **Feels** | Guilty after scrolling, anxious about deadlines, tired | Guilty when he's late for class, otherwise defensive | Jumpy, scared of missing out, under pressure from exams and her parents |
| **Pains** | Wasted time, broken focus, poor sleep | Exhaustion, falling grades | Constant urge to check, conflict with parents |
| **Gains** | Finishing work earlier, feeling calm | More energy while keeping his friends | Calm focus and privacy |

### Emotional journey maps (a typical school day)

The emotion score runs from -2 (very bad) to +2 (very good). The full illustrated maps are in `assets/stage1/journey-maps.png`.

**Aanya**
| Time | 7:00 wakes, checks phone in bed | 3:45 home, scrolls "for 5 min" | 7:00 starts IA | 7:20 picks up phone | 8:10 realises 50 min have gone | 11:30 scrolls in bed | 12:40 sleeps |
|---|---|---|---|---|---|---|---|
| Emotion | 0 | +1 | 0 | +1 | **-2** | -1 | -2 |
| Opportunity for MindPatch | Morning no-phone habit | | Focus block | **Friction moment** | Kind re-start, not guilt | **Wind-down prompt** | |

**Rohan**
| Time | 8:50 wakes late | 9:00 rushes to class | 2:00 sleepy in lab | 10:00 pm games with friends | 1:30 am one more match | 2:10 sleeps |
|---|---|---|---|---|---|---|
| Emotion | -1 | -2 | -1 | **+2** | +1 | -1 |
| Opportunity | Sleep insight | | Data about his own pattern | Respect this time | **Agreed cut-off nudge** | |

**Meher**
| Time | 6:30 checks Snap streaks | 4:30 home, WhatsApp | 6:00 tuition, phone buzzing | 8:00 homework, checks every 5 min | 9:30 parents take phone | 10:30 lies awake worrying |
|---|---|---|---|---|---|---|
| Emotion | 0 | +1 | -1 | **-2** | -1 | -2 |
| Opportunity | Notification digest | | Quiet hours | **Pause before opening + 25-min focus** | Self-set limits instead of parental ones | Calming journal prompt |

---

## 12. Defining the problem

### Root cause (5 Whys, for Aanya)
1. **Why** is she tired and behind? She sleeps late and loses study time.
2. **Why?** She keeps picking up her phone while studying and in bed.
3. **Why?** When she feels stressed or stuck, the phone gives instant relief.
4. **Why does that keep happening?** The apps are built to keep her there, and nothing in that moment offers a better option.
5. **Why don't current tools help?** They show numbers or block apps, which feels like punishment. They don't respond to how she *feels* or *when* she needs help.

**Root cause:** the problem isn't the phone itself. **At the moment of stress, the easiest option is the phone, and no tool offers an easier, better one.**

### Point-of-view statements
- **Aanya** needs a way to step away from her phone *at the moment stress hits*, because scrolling feels like a break but leaves her more behind and more anxious.
- **Rohan** needs to keep his social gaming but have a cut-off he agrees with, because lectures the next day suffer and preachy apps make him give up.
- **Meher** needs to calm the constant urge to check, privately and on her own terms, because rules imposed on her cause conflict and don't stop the anxiety.

### Problem statement
> **Students aged 15-20 often turn to their phones when they're stressed or tired. That brings quick relief but costs them sleep, focus and mood. Current tools either show a guilt-inducing number or block apps, so students ignore them or stop using them. MindPatch needs to notice these moments using mood, phone use and timetable, and offer one small, better action, without judging the student.**

### How Might We questions (taken into Stage 2)
- HMW make stepping away from the phone *easier* than opening Instagram at 11 pm?
- HMW help students notice how their mood and phone use are connected, in under 10 seconds a day?
- HMW reward progress without punishing a missed day?
- HMW time a nudge so it arrives when the student is free to act on it?
- HMW respect privacy so students (and not their parents) own their data?

### Design principles (from the evidence)
1. **Nudge, never nag.** Suggestions can always be skipped; no hard blocking. *(Thaler & Sunstein; Meher's conflict with parents)*
2. **Every prompt comes with an action.** No reminders that are just messages. *(one sec: the message alone didn't work)*
3. **Small and specific.** 5-20 minute breaks, a 30-minute social budget. *(Hunt 2018; Fogg)*
4. **Timing over totals.** Focus on night-time, study time and stress moments. *(sleep review; Goldilocks)*
5. **Progress pauses, it never breaks.** *(Lally 2010; Silverman & Barasch 2023)*
6. **The app should make you use it less.** Clear end points, no feed. *(Hook Model; Baumel 2019)*
7. **Private by default.** Data stays on the student's phone. *(Meher; privacy concerns in Section 10)*

### Success measures (to test in Stage 5)
- Mood check-in takes under 10 seconds.
- At least 2 of 3 testers understand *why* the planner suggested a break.
- No tester reports feeling guilty or judged.

---

## 13. Mood board

See `assets/stage1/mood-board.png`.

| Element | Choice | Why |
|---------|--------|-----|
| **Feeling** | "A deep breath after a long day": calm, light, safe, gently optimistic | The app appears in stressful moments, so it must lower the heart rate, not raise it |
| **Colour** | A "dusk" palette: periwinkle `#B4B3F2` (calm highlights), dusk indigo `#4547B8` (buttons, passes WCAG AA with white text), pastel blue `#9EC3E8` (trust, data), sage `#9CC7AE` (growth, success), apricot `#F2BE95` (journal warmth), midnight ink `#1C1F3B` (text) on a warm cream background `#FAF6EE` | The brief asks for calming hues like lavender and pastel blue. I moved from pure lavender to periwinkle and indigo, which feel like the evening sky, and used warm cream instead of cold white so the app feels softer at night. Red is left out entirely so that nothing reads as a warning |
| **Type** | A rounded sans-serif for the interface, with a soft serif for journal headings | Friendly and readable; the serif makes the journal feel personal |
| **Imagery** | Growing plants, soft clouds, the evening sky; illustration, not stock photos | Growth = progress; plants don't "die" in MindPatch |
| **UI style** | Large rounded cards, lots of space, one action per screen, gentle motion (a breathing circle) | Low cognitive load, as the brief requires |
| **Avoid** | Red badges, infinite feeds, confetti explosions, dense charts, leaderboards | These are the stress triggers the app is trying to remove |

---

## References

Baumel, A., Muench, F., Edan, S., & Kane, J. M. (2019). Objective user engagement with mental health apps: Systematic search and panel-based usage analysis. *Journal of Medical Internet Research, 21*(9), e14567. https://doi.org/10.2196/14567

Common Sense Media. (2023). *Constant companion: A week in the life of a young person's smartphone use.* https://www.commonsensemedia.org/press-releases/teens-are-bombarded-with-hundreds-of-notifications-a-day

Dibben, G. O., Martin, A., Shore, C. B., et al. (2023). Adolescents' interactive electronic device use, sleep and mental health: A systematic review of prospective studies. *Journal of Sleep Research.* https://pmc.ncbi.nlm.nih.gov/articles/PMC10909457/

Eyal, N. (2014). *Hooked: How to build habit-forming products.* Portfolio.

Fogg, B. J. (2009). A behavior model for persuasive design. *Persuasive '09.* https://behaviormodel.org/

Grüning, D. J., Riedel, F., & Lorenz-Spreen, P. (2023). Directing smartphone use through the self-nudge app one sec. *PNAS, 120*(8), e2213114120. https://doi.org/10.1073/pnas.2213114120

Hunt, M. G., Marx, R., Lipson, C., & Young, J. (2018). No more FOMO: Limiting social media decreases loneliness and depression. *Journal of Social and Clinical Psychology, 37*(10), 751–768.

Joseph, J., Varghese, A., VR, V., Dhandapani, M., Grover, S., Sharma, S., Khakha, D., Mann, S., & Varkey, B. P. (2021). Prevalence of internet addiction among college students in the Indian setting: A systematic review and meta-analysis. *General Psychiatry, 34*(4), e100496. https://gpsych.bmj.com/content/34/4/e100496

Lahtinen, O., Aaltonen, J., Kaakinen, J., Franklin, L., & Hyönä, J. (2023). The effects of app-based mindfulness practice on the well-being of university students and staff. *Current Psychology, 42*(6), 4412–4421.

Lally, P., van Jaarsveld, C. H. M., Potts, H. W. W., & Wardle, J. (2010). How are habits formed: Modelling habit formation in the real world. *European Journal of Social Psychology, 40*(6), 998–1009.

Lambert, J., Barnstable, G., Minter, E., Cooper, J., & McEwan, D. (2022). Taking a one-week break from social media improves well-being, depression, and anxiety. *Cyberpsychology, Behavior, and Social Networking, 25*(5), 287–293.

Mark, G. (2023). *Attention span: A groundbreaking way to restore balance, happiness and productivity.* Hanover Square Press.

NCERT Manodarpan. (2022). *Mental health and well-being of school students: A survey.* Reported in Scroll.in: https://scroll.in/latest/1032277/

OECD. (2023). *PISA 2022 results (Volume II).* OECD Publishing.

OECD. (2024). *Students, digital devices and success.* OECD Publishing.

Odgers, C. L., & Jensen, M. R. (2020). Adolescent mental health in the digital age: Facts, fears, and future directions. *Journal of Child Psychology and Psychiatry, 61*(3), 336–348.

Przybylski, A. K., & Weinstein, N. (2017). A large-scale test of the Goldilocks hypothesis. *Psychological Science, 28*(2), 204–215.

Saleem, S. M., & Jan, S. S. (2024). A cross-sectional study of mental health effects of excessive screen time and social media use among Indian adolescents and young adults. *Journal of Nature and Science of Medicine, 7*(3), 210–217.

Silverman, J., & Barasch, A. (2023). On or off track: How (broken) streaks affect consumer decisions. *Journal of Consumer Research, 49*(6), 1095–1117.

Thaler, R. H., & Sunstein, C. R. (2008). *Nudge: Improving decisions about health, wealth, and happiness.* Yale University Press.

WHO Regional Office for Europe. (2024). *Teens, screens and mental health* (HBSC 2022). https://www.who.int/europe/news-room/25-09-2024-teens--screens-and-mental-health

Yang, E., Schamber, E., Meyer, R. M. L., & Gold, J. I. (2018). Happier Healers: Randomized controlled trial of mobile mindfulness for stress management. *Journal of Alternative and Complementary Medicine, 24*(5), 505–513.
