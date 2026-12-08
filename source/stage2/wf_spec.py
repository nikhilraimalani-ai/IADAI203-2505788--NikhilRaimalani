# Run from the repo root: python3 source/stage2/wf_spec.py
"""Single source of truth for the Stage 2 low-fi wireframes.
Produces build/wf_spec.json (used for both the SVG board and the Figma build)."""
import json

W, H = 300, 620
INK, MID, LIGHT, FAINT, RED = '#3A3A3A', '#8C8C8C', '#D9D9D9', '#EFEFEF', '#D2492A'

def R(x, y, w, h, r=8, fill=FAINT, stroke=None, dash=False, sw=1.5):
    return dict(t='rect', x=x, y=y, w=w, h=h, r=r, fill=fill, stroke=stroke, dash=dash, sw=sw)
def T(x, y, s, txt, w=400, c=INK, width=None, align='left'):
    return dict(t='text', x=x, y=y, s=s, txt=txt, w=w, c=c, width=width, align=align)
def C(cx, cy, r, fill=FAINT, stroke=None, sw=1.5, dash=False):
    return dict(t='circle', cx=cx, cy=cy, r=r, fill=fill, stroke=stroke, sw=sw, dash=dash)
def L(x, y, w, c=LIGHT, h=8):          # placeholder text line
    return R(x, y, w, h, r=4, fill=c)
def BTN(x, y, w, label, h=38, dark=True):
    return [R(x, y, w, h, r=10, fill=INK if dark else '#FFFFFF', stroke=None if dark else INK),
            T(x, y + h/2 - 7, 12, label, 700, '#FFFFFF' if dark else INK, w, 'center')]
def NOTE(n, x, y):
    x = x - 12
    return [C(x, y, 9, fill=RED), T(x - 9, y - 7, 11, str(n), 700, '#FFFFFF', 18, 'center')]
def STATUS():
    return [T(18, 12, 10, '9:41', 700), R(W-52, 14, 34, 8, r=3, fill=LIGHT)]
def NAV(active):
    out = [R(0, H-54, W, 54, r=0, fill='#FFFFFF', stroke=LIGHT)]
    labels = ['Today', 'Plan', 'Journal', 'Garden', 'Me']
    for i, l in enumerate(labels):
        cx = 30 + i*60
        on = (l == active)
        out += [R(cx-9, H-46, 18, 18, r=5, fill=INK if on else LIGHT), T(cx-30, H-24, 9, l, 700 if on else 400, INK if on else MID, 60, 'center')]
    return out
def TOP(title, sub=None, back=True):
    out = []
    if back: out += [C(30, 52, 13, fill='#FFFFFF', stroke=INK), T(23, 45, 12, '‹', 700, INK, 14, 'center')]
    x = 52 if back else 18
    if sub: out += [T(x, 36, 9, sub, 400, MID)]
    out += [T(x, 48 if sub else 40, 15, title, 700)]
    return out

screens = []

# 0 ONBOARDING
e = STATUS() + [T(18, 34, 9, 'SET-UP · 3 OF 4', 700, MID), T(18, 48, 16, 'Your week & privacy', 700),
    T(18, 74, 10, 'Study blocks (no nudges here)', 700)]
for i, (d, blk) in enumerate([('Mon', 0.55), ('Tue', 0.5), ('Wed', 0.6), ('Thu', 0.45), ('Fri', 0.5)]):
    y = 92 + i*24
    e += [T(18, y, 10, d, 400, MID), R(52, y-2, 230, 14, r=4, fill=FAINT), R(52 + 230*0.45, y-2, 230*0.3, 14, r=4, fill=MID)]
e += [T(18, 222, 10, 'Sleep goal', 700), R(18, 238, 264, 36, r=10, fill='#FFFFFF', stroke=LIGHT), T(30, 249, 12, '11:45 pm', 700), L(210, 252, 56)]
e += [T(18, 290, 10, 'Quiet hours', 700), R(18, 306, 264, 36, r=10, fill='#FFFFFF', stroke=LIGHT), T(30, 317, 12, '11:30 pm – 7:00 am', 700)]
e += [T(18, 358, 10, 'Your data', 700)]
for i, lab in enumerate(['Read screen time (totals only)', 'Store journal on this phone only', 'Share anything with others']):
    y = 376 + i*34
    on = i < 2
    e += [R(18, y, 264, 28, r=8, fill=FAINT), T(28, y+8, 10, lab, 400), R(244, y+7, 28, 14, r=7, fill=INK if on else LIGHT), C(265 if on else 251, y+14, 5, fill='#FFFFFF')]
e += BTN(18, 520, 264, 'Continue')
e += [T(18, 568, 9, 'You can change any of this later in Me › Privacy', 400, MID, 264, 'center')]
e += NOTE(1, 290, 100) + NOTE(2, 290, 316) + NOTE(3, 290, 400)
screens.append(dict(id='0', name='0 · Onboarding: week & privacy', els=e, notes=[
  'Study blocks become quiet hours automatically (SCAMPER: Put to other use)',
  'Sleep goal drives the wind-down nudge',
  'Consent is explicit and off by default for sharing (private by default)']))

# 1 HOME
e = STATUS() + [T(18, 34, 9, 'Monday, 7 December', 400, MID), T(18, 48, 17, 'Good evening, Aanya', 700)]
e += [R(18, 80, 264, 112, r=16, fill=FAINT), T(32, 94, 9, 'EVENING CHECK-IN', 700, MID), T(32, 110, 14, "How's your head feeling?", 700), L(32, 132, 170)] + BTN(32, 148, 130, 'Check in · 10 sec', h=32)
tiles = [('Mood', 'last: 2/5'), ('Screen', '6h 20m'), ('Journal', '1 line'), ('Garden', '12 of 14')]
for i, (a, b) in enumerate(tiles):
    x = 18 + (i % 2)*136; y = 204 + (i//2)*76
    e += [R(x, y, 128, 66, r=14, fill='#FFFFFF', stroke=LIGHT), R(x+10, y+10, 22, 22, r=7, fill=LIGHT), T(x+10, y+38, 11, a, 700), T(x+10, y+52, 9, b, 400, MID)]
e += [R(18, 362, 264, 92, r=16, fill='#FFFFFF', stroke=INK, dash=True), T(32, 374, 12, "Tonight's plan", 700), R(232, 372, 36, 16, r=8, fill=LIGHT), T(232, 375, 8, 'AI', 700, INK, 36, 'center'),
      L(32, 400, 150), L(232, 400, 36, MID), L(32, 422, 130), L(232, 422, 36, MID)]
e += [R(18, 466, 264, 50, r=14, fill=FAINT), R(30, 478, 26, 26, r=8, fill=LIGHT), T(66, 478, 9, 'TIP OF THE DAY', 700, MID), L(66, 494, 140)]
e += NAV('Today')
e += NOTE(1, 290, 136) + NOTE(2, 290, 240) + NOTE(3, 290, 408)
screens.append(dict(id='1', name='1 · Home / Today', els=e, notes=[
  'One main action on the screen: the 10-second check-in',
  'Four shortcuts: every feature is max 2 taps away',
  "Preview of tonight's plan, so the AI never feels hidden"]))

# 2 MOOD
e = STATUS() + TOP('How are you feeling?', 'STEP 1 OF 2')
e += [R(18, 78, 264, 186, r=18, fill=FAINT), C(150, 134, 38, fill='#FFFFFF', stroke=INK), T(112, 118, 30, '😕', 400, INK, 76, 'center'),
      T(18, 182, 14, 'A bit low', 700, INK, 264, 'center'), L(90, 202, 120), R(36, 226, 228, 8, r=4, fill=LIGHT), C(97, 230, 11, fill='#FFFFFF', stroke=INK, sw=2.5)]
for i, l in enumerate(['1', '2', '3', '4', '5']):
    e += [T(30 + i*57, 244, 9, l, 400, MID, 20, 'center')]
e += [T(18, 280, 11, "What's behind it? (optional)", 700)]
chips = [('Stressed', 66, 1), ('Tired', 50, 1), ('Anxious', 62, 0), ('Calm', 46, 0), ('Focused', 62, 0), ('Lonely', 54, 0), ('Happy', 52, 0)]
x, y = 18, 298
for lab, w, on in chips:
    if x + w > 282: x, y = 18, y + 34
    e += [R(x, y, w, 26, r=13, fill=LIGHT if on else '#FFFFFF', stroke=INK if on else LIGHT), T(x, y+7, 10, lab, 700 if on else 400, INK, w, 'center')]
    x += w + 8
e += [T(18, 380, 11, 'Note (optional)', 700), R(18, 396, 264, 60, r=12, fill='#FFFFFF', stroke=LIGHT), L(30, 410, 180)]
e += BTN(18, 560, 264, 'Next: screen time')
e += NOTE(1, 290, 134) + NOTE(2, 290, 232) + NOTE(3, 290, 316)
screens.append(dict(id='2', name='2 · Mood Logger', els=e, notes=[
  'Face and card colour change as you slide (instant feedback)',
  'One swipe = done. Target: under 10 seconds (Fogg: ability)',
  'Tags are optional; they help the AI understand why']))

# 3 SCREEN TIME
e = STATUS() + TOP("Today's screen time", 'STEP 2 OF 2')
e += [R(18, 74, 264, 30, r=10, fill=FAINT), R(22, 78, 128, 22, r=8, fill='#FFFFFF'), T(22, 83, 10, 'Synced', 700, INK, 128, 'center'), T(150, 83, 10, 'Enter manually', 400, MID, 128, 'center')]
e += [R(18, 114, 264, 104, r=16, fill='#FFFFFF', stroke=LIGHT), C(66, 166, 36, fill='#FFFFFF', stroke=INK, sw=8), T(30, 158, 12, '6h 20m', 700, INK, 72, 'center'), T(30, 174, 8, 'goal 5h', 400, MID, 72, 'center'),
      L(118, 140, 140), L(118, 158, 120), L(118, 176, 90)]
e += [T(18, 232, 11, 'When you used it', 700)]
# timeline strip 6am-2am
hours = [0.1, .3, .2, .1, .1, .2, .5, .4, .2, .3, .6, .8, .5, .9, 1.0, .7]
for i, v in enumerate(hours):
    shade = '#E3E3E3' if v < .4 else ('#A6A6A6' if v < .75 else INK)
    e += [R(18 + i*16.5, 250, 14, 26, r=3, fill=shade)]
e += [T(18, 280, 8, '6 am', 400, MID), T(130, 280, 8, '3 pm', 400, MID), T(250, 280, 8, '1 am', 400, MID)]
e += [T(18, 302, 11, 'By category', 700)]
for i, (lab, frac, budget) in enumerate([('Study', .42, None), ('Social', .33, .2), ('Video', .17, None), ('Games', .08, None)]):
    y = 322 + i*30
    e += [T(18, y, 10, lab, 400), R(70, y+2, 210, 8, r=4, fill=FAINT), R(70, y+2, 210*frac, 8, r=4, fill=MID)]
    if budget: e += [R(70 + 210*budget, y-2, 2, 16, r=1, fill=RED), T(70 + 210*budget + 4, y-12, 8, 'budget 30 min', 700, RED)]
e += BTN(18, 560, 264, '✦ Get my detox plan')
e += NOTE(1, 290, 89) + NOTE(2, 290, 262) + NOTE(3, 290, 330)
screens.append(dict(id='3', name='3 · Screen-Time Dashboard', els=e, notes=[
  'Synced by default; manual entry is the backup (self-reports are unreliable)',
  'NEW: "when" timeline. Late-night use matters more than totals',
  'Social budget marker (~30 min/day, Hunt et al. 2018). No red totals']))

# 4 PLANNER
e = STATUS() + [T(18, 34, 9, 'Monday evening', 400, MID), T(18, 48, 17, "Tonight's plan", 700)]
e += [R(18, 72, 264, 84, r=14, fill=FAINT, stroke=INK, dash=True), T(30, 82, 10, '✦ Why this plan?', 700), L(30, 102, 230), L(30, 116, 220), L(30, 130, 160)]
e += [R(26, 172, 2, 280, r=1, fill=LIGHT)]
for i, (tm, h, act) in enumerate([('9:45 PM · 20 MIN', 96, True), ('10:10 PM · 45 MIN', 64, False), ('10:45 PM', 64, False)]):
    y = [168, 276, 352][i]
    e += [C(27, y+14, 6, fill=INK if act else '#FFFFFF', stroke=INK), R(42, y, 240, h, r=14, fill='#FFFFFF', stroke=LIGHT),
          T(54, y+10, 8, tm, 700, MID), L(54, y+26, 150, MID, 10), L(54, y+44, 170)]
    if act: e += BTN(54, y+60, 86, 'Start', h=26) + BTN(148, y+60, 86, 'Not now', h=26, dark=False)
e += [R(18, 432, 264, 40, r=12, fill=FAINT), R(28, 444, 16, 16, r=4, fill=LIGHT), L(52, 450, 190)]
e += NAV('Plan')
e += NOTE(1, 290, 112) + NOTE(2, 290, 214) + NOTE(3, 290, 452)
screens.append(dict(id='4', name='4 · AI Detox Planner', els=e, notes=[
  '"Why this?" shows which data led to the plan (AI transparency)',
  'Max 3 suggestions; "Not now" is as easy as "Start"',
  'Quiet hours reminder: no nudges at night or in study blocks']))

# 5 PAUSE CARD
e = [R(0, 0, W, H, r=26, fill='#BDBDBD')] + STATUS() + [R(18, 40, 264, 140, r=12, fill='#CFCFCF'), R(18, 192, 264, 140, r=12, fill='#CFCFCF')]
e += [R(0, 250, W, 370, r=26, fill='#FFFFFF'), R(130, 260, 40, 4, r=2, fill=LIGHT),
      T(18, 280, 9, 'BEFORE YOU OPEN INSTAGRAM', 700, MID), T(18, 296, 16, "You're in a study block.", 700), T(18, 316, 16, 'Take 5 instead?', 700),
      C(150, 362, 22, fill=FAINT, stroke=INK, dash=True), T(128, 356, 10, '5s', 700, INK, 44, 'center')]
for i, lab in enumerate(['🤸 5-min stretch', '🌬 1 breathing round', '💧 Get water']):
    y = 398 + i*42
    e += [R(18, y, 264, 34, r=10, fill=FAINT if i else '#FFFFFF', stroke=INK if i == 0 else None), T(30, y+10, 12, lab, 700 if i == 0 else 400)]
e += BTN(18, 528, 264, 'Open Instagram anyway', h=34, dark=False)
e += NOTE(1, 290, 300) + NOTE(2, 290, 362) + NOTE(3, 290, 545)
screens.append(dict(id='5', name='5 · Pause card (pop-up nudge)', els=e, notes=[
  'Says WHY it appeared (study block / after 11 pm), never "you used too much"',
  'Short 5-second pause = friction (one sec study, PNAS 2023)',
  '"Open anyway" same size as the others: nudge, never block. Max once / 30 min']))

# 6 BREAK + REWARD
e = STATUS() + TOP('Phone-free break', None)
e += [C(150, 170, 92, fill=FAINT), C(150, 170, 68, fill=LIGHT), C(150, 170, 44, fill='#FFFFFF', stroke=INK), T(106, 160, 18, '20:00', 700, INK, 88, 'center'), T(106, 182, 8, 'breathe in…', 400, MID, 88, 'center')]
for i in range(3):
    y = 286 + i*28
    e += [C(30, y+6, 9, fill=FAINT), T(24, y, 9, str(i+1), 700, INK, 12, 'center'), L(48, y+2, [170, 120, 150][i])]
e += [R(0, 382, W, 238, r=22, fill='#FFFFFF', stroke=INK), R(130, 392, 40, 4, r=2, fill=LIGHT), C(150, 430, 20, fill=FAINT, stroke=INK, dash=True), T(130, 423, 9, 'plant', 400, MID, 40, 'center'),
      T(18, 458, 14, 'Break done', 700, INK, 264, 'center'), T(18, 478, 10, '12 of the last 14 days', 400, MID, 264, 'center')] + BTN(18, 504, 264, 'Write 1 good thing') + BTN(18, 550, 264, 'See my garden', dark=False)
e += NOTE(1, 290, 170) + NOTE(2, 290, 300) + NOTE(3, 290, 440)
screens.append(dict(id='6', name='6 · Break timer + reward', els=e, notes=[
  'Breathing circle paces the break (4 s in / 4 s out)',
  'Three tiny steps, no thinking needed',
  'Instant reward sheet: the plant grows. Progress shown as "12 of 14"']))

# 7 JOURNAL
e = STATUS() + [T(18, 34, 9, 'Gratitude journal', 400, MID), T(18, 48, 17, "Today's good things", 700)]
e += [R(18, 74, 264, 196, r=16, fill=FAINT), T(30, 88, 11, 'Three small good things', 700), R(218, 86, 52, 16, r=8, fill='#FFFFFF'), T(218, 89, 8, '🔒 private', 400, MID, 52, 'center'),
      T(30, 108, 9, 'Prompt changes daily: "Something someone did for you?"', 400, MID, 240)]
for i in range(3):
    y = 136 + i*34
    e += [T(30, y, 11, str(i+1), 700, MID), R(46, y+16, 222, 1.5, r=1, fill=MID)] + ([L(46, y+2, 160, INK, 9)] if i == 0 else [])
e += [T(30, 244, 9, 'Mood tag', 400, MID), C(84, 249, 6, fill=MID)] + BTN(196, 236, 74, 'Save', h=26)
e += [T(18, 288, 11, 'Past entries', 700)]
for i in range(3):
    y = 306 + i*56
    e += [R(18, y, 264, 46, r=12, fill='#FFFFFF', stroke=LIGHT), R(28, y+8, 5, 30, r=2, fill=MID), L(42, y+10, 60, MID), L(42, y+26, 200)]
e += NAV('Journal')
e += NOTE(1, 290, 94) + NOTE(2, 290, 152) + NOTE(3, 290, 250)
screens.append(dict(id='7', name='7 · Gratitude Journal', els=e, notes=[
  'Private by default: stored only on the phone',
  'Prompt rotates so it never feels repetitive (Reflectly complaint)',
  'Mood colour tag links each entry to how the day felt']))

# 8 HABITS
e = STATUS() + [T(18, 34, 9, 'Habits & rewards', 400, MID), T(18, 48, 17, 'Your calm garden', 700)]
e += [R(18, 72, 264, 110, r=16, fill=FAINT), R(30, 84, 70, 86, r=10, fill='#FFFFFF', stroke=INK, dash=True), T(30, 120, 9, 'plant', 400, MID, 70, 'center'),
      T(112, 88, 9, 'This fortnight', 400, MID), T(112, 102, 16, '12 of 14 days', 700)]
for i in range(7):
    st = 'rest' if i == 2 else ('today' if i == 6 else 'done')
    e += [C(120 + i*22, 150, 9, fill=INK if st == 'done' else '#FFFFFF', stroke=INK if st != 'done' else None, dash=(st == 'rest'))]
e += [T(18, 192, 9, "Missed a day? The plant rests. It never dies.", 400, MID, 264)]
e += [R(18, 212, 264, 170, r=16, fill='#FFFFFF', stroke=LIGHT), T(30, 224, 11, 'Today', 700), T(220, 224, 9, '2 of 5', 400, MID)]
for i in range(5):
    y = 246 + i*26
    done = i < 2
    e += [R(30, y, 16, 16, r=5, fill=INK if done else '#FFFFFF', stroke=INK), L(56, y+4, [140, 100, 120, 110, 130][i])]
e += [R(18, 392, 264, 46, r=14, fill='#FFFFFF', stroke=LIGHT), T(30, 402, 10, 'Weekly goal', 700), R(30, 420, 240, 8, r=4, fill=FAINT), R(30, 420, 150, 8, r=4, fill=MID)]
e += [T(18, 452, 11, 'Badges', 700)]
for i in range(4):
    e += [R(18 + i*68, 470, 52, 52, r=14, fill=LIGHT if i < 2 else '#FFFFFF', stroke=None if i < 2 else LIGHT, dash=(i >= 2))]
e += NAV('Garden')
e += NOTE(1, 290, 102) + NOTE(2, 290, 150) + NOTE(3, 290, 495)
screens.append(dict(id='8', name='8 · Habit Tracker & Rewards', els=e, notes=[
  '"12 of 14 days" instead of a streak number (Silverman & Barasch 2023)',
  'Dashed dot = rest day. Progress pauses, never resets (Lally 2010)',
  'Badges reward behaviours (breaks, wind-downs), not time spent in the app']))

# 9 TIP + DONE
e = STATUS() + [T(18, 34, 9, 'Daily wellness tip', 400, MID), T(18, 48, 17, 'One small thing', 700)]
e += [R(18, 74, 264, 230, r=18, fill=FAINT), R(32, 88, 40, 40, r=12, fill=LIGHT), T(32, 140, 14, 'The 20-20-20 rule', 700), L(32, 164, 220), L(32, 178, 200),
      R(32, 196, 236, 56, r=12, fill='#FFFFFF'), T(42, 204, 9, 'WHY YOU', 700, MID), L(42, 220, 200), L(42, 234, 150)] + BTN(32, 262, 90, 'Save tip', h=28) + BTN(130, 262, 100, 'Remind me', h=28, dark=False)
e += [R(18, 320, 264, 170, r=18, fill='#FFFFFF', stroke=INK), C(150, 352, 16, fill=FAINT), T(18, 378, 14, "You're done for today", 700, INK, 264, 'center'), L(60, 400, 180), L(80, 414, 140)] + BTN(36, 436, 228, 'Close MindPatch')
e += NAV('Me')
e += NOTE(1, 290, 150) + NOTE(2, 290, 222) + NOTE(3, 290, 400)
screens.append(dict(id='9', name="9 · Daily tip + you're done", els=e, notes=[
  'One tip a day, not a library (Headspace had too much choice)',
  'Linked to your own data: "You looked at screens 40 min straight 3 times today"',
  'The app ends the session: it wants you to use it less']))

json.dump(dict(W=W, H=H, screens=screens), open('source/stage2/wf_spec.json', 'w'), ensure_ascii=False)
print(len(screens), 'screens', sum(len(s['els']) for s in screens), 'elements')
