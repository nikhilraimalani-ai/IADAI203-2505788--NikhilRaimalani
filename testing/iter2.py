"""
Iteration 2 (v1.1 -> v1.2): fixes for the round-2 findings.
Unlike iteration 1, every change here must match exactly once, or the script stops.
(Round 2 found that one iteration-1 fix had silently matched nothing.)
"""
import sys
P = sys.argv[1] if len(sys.argv) > 1 else "screens.html"   # the screens file to change in place
s = open(P, encoding="utf-8").read()
log = []


def rep(old, new, fid, count=1):
    global s
    n = s.count(old)
    assert n == count, f"{fid}: expected {count}, found {n}: {old[:90]}"
    s = s.replace(old, new)
    log.append(fid)


# R2-1 (audit): iteration 1's fix for the mood-scale labels matched nothing on screen 03
rep('font-size:11px;font-weight:600;color:#6E6D86"><span>Very low</span>', 'font-size:11px;font-weight:600;color:#585C78"><span>Very low</span>', "R2-1 screen 03 mood labels 4.3:1 (missed in iteration 1)")
# R2-2: disabled button said nothing about why it was disabled (and was 2.2:1)
rep('background:#E8E4F6;color:#9A98B8;font-size:16px;font-weight:600;display:flex;align-items:center;justify-content:center">Next: screen time</div>',
    'background:#E8E4F6;color:#585C78;font-size:16px;font-weight:600;display:flex;align-items:center;justify-content:center">Pick a face to continue</div>', "R2-2 disabled button explains itself")
# R2-3: 'optional' labels in the subtle grey
rep('<span style="font-size:13px;color:#6E6D86;margin-left:6px">optional</span>', '<span style="font-size:13px;color:#585C78;margin-left:6px">optional</span>', "R2-3 'optional' labels", count=2)

# F11: does the AI read the note? (it doesn't)
rep('<div style="position:absolute;right:14px;bottom:10px;font-size:11px;color:#6E6D86">48/140</div>', '<div style="position:absolute;right:14px;bottom:10px;font-size:11px;color:#585C78">48/140</div>', "R2-3 counter")
rep('<div class="btn" data-go="s05" style="position:absolute;left:20px;top:760px;width:353px">Next: screen time</div>',
    '<div style="position:absolute;left:20px;top:696px;width:353px;font-size:12px;line-height:16px;color:#585C78">Only you see notes. The plan uses your mood and tags, never this text.</div>\n  <div class="btn" data-go="s05" style="position:absolute;left:20px;top:760px;width:353px">Next: screen time</div>', "F11 note privacy line")

# F8 + F12 + layout: plan screen
rep('<div style="position:absolute;left:30px;top:304px;width:2px;height:350px;background:#ECE6DA"></div>', '<div style="position:absolute;left:30px;top:304px;width:2px;height:290px;background:#ECE6DA"></div>', "F12 timeline line")
rep('<div style="position:absolute;left:24px;top:476px;width:14px;height:14px;border-radius:7px;background:#FFFFFF;border:3px solid #B4B3F2"></div>\n  <div class="card" style="position:absolute;left:52px;top:462px;width:321px;height:104px">',
    '<div style="position:absolute;left:24px;top:470px;width:14px;height:14px;border-radius:7px;background:#FFFFFF;border:3px solid #B4B3F2"></div>\n  <div class="card" style="position:absolute;left:52px;top:456px;width:321px;height:104px">', "F12 focus card up")
rep('<div style="position:absolute;left:24px;top:596px;width:14px;height:14px;border-radius:7px;background:#FFFFFF;border:3px solid #B4B3F2"></div>\n  <div class="card" style="position:absolute;left:52px;top:582px;width:321px;height:86px">',
    '<div style="position:absolute;left:24px;top:584px;width:14px;height:14px;border-radius:7px;background:#FFFFFF;border:3px solid #B4B3F2"></div>\n  <div class="card" style="position:absolute;left:52px;top:570px;width:321px;height:80px">', "F12 wind-down card up")
rep('<div style="position:absolute;left:20px;top:680px;width:353px;height:40px;border-radius:12px;background:#E4F0E6;gap:8px;padding:0 12px;font-size:12.5px;color:#2D6A4F;font-weight:500" class="row"><span style="font-size:15px">🔕</span>Quiet hours on: no nudges 11:30 pm to 7 am or in study blocks.</div>',
    '''<div class="row" style="position:absolute;left:20px;top:658px;width:353px;height:56px;border-radius:14px;background:#FFFFFF;border:1.5px solid #ECE6DA;padding:0 6px 0 12px;gap:6px">
    <div style="flex:1;min-width:0;font-size:12.5px;line-height:16px"><b>Tomorrow:</b> get group chats together at 7 and 8 pm only?</div>
    <div role="button" style="height:44px;padding:0 6px;display:flex;align-items:center;font-size:13px;font-weight:600;color:#585C78;white-space:nowrap;flex:none">Not now</div><div class="btn sm sec" style="width:auto;padding:0 12px;font-size:13px;flex:none" role="button">Turn on</div>
  </div>
  <div style="position:absolute;left:20px;top:720px;width:353px;height:36px;border-radius:12px;background:#E4F0E6;gap:8px;padding:0 12px;font-size:12px;color:#2D6A4F;font-weight:500" class="row"><span style="font-size:14px">🔕</span>No notifications 11:30 pm to 7 am or in study blocks.</div>''',
    "F8 quiet-hours wording + F12 digest suggestion (R9)")

# F7 + F13: pause card
rep('<div data-go="s08" style="position:absolute;left:20px;top:176px;width:353px;height:64px;border-radius:18px;background:#ECECFC;border:2px solid #4547B8" class="row">',
    '<div data-go="s08" style="position:absolute;left:20px;top:176px;width:353px;height:64px;border-radius:18px;background:#F3EEE4" class="row">', "F7 no option looks pre-selected")
rep('<div style="font-size:15px;font-weight:700;color:#1C1F3B">5-minute stretch</div>', '<div style="font-size:15px;font-weight:600;color:#1C1F3B">5-minute stretch</div>', "F7 equal weight")
rep('<div style="position:absolute;left:24px;top:122px;width:262px;font-size:14px;line-height:20px;color:#585C78">Your IA focus block runs until 10:45 pm.</div>',
    '<div style="position:absolute;left:24px;top:122px;width:262px;font-size:14px;line-height:20px;color:#585C78">Your IA focus block runs until 10:45 pm.</div>\n    <div style="position:absolute;right:24px;top:128px;width:72px;text-align:center;font-size:11px;font-weight:600;color:#585C78">3-sec pause</div>', "F7 countdown labelled")
rep('<div class="scrim" style="background:rgba(16,18,40,.55)"></div>',
    '<div class="scrim" style="background:rgba(16,18,40,.55)"></div>\n  <div style="position:absolute;left:16px;top:72px;width:361px;font-size:13px;font-weight:600;color:#FFFFFF">You opened Instagram during your focus block</div>', "F13 context for the pause card")
rep('<div style="position:absolute;left:20px;top:474px;width:353px;text-align:center;font-size:12px;line-height:17px;color:#6E6D86">Your choice is always respected.', '<div style="position:absolute;left:20px;top:474px;width:353px;text-align:center;font-size:12px;line-height:17px;color:#585C78">Your choice is always respected.', "R2-3 pause footnote")

# F15: break screen said "Breathe in" before the break had started
rep('<div style="position:absolute;left:62px;top:154px;width:156px;text-align:center;font-size:14px;color:#585C78">Breathe in…</div>',
    '<div style="position:absolute;left:62px;top:154px;width:156px;text-align:center;font-size:14px;color:#585C78">Ready when you are</div>', "F15 break not started yet")

# F9 + F14: garden insight caveat, dot legend
rep('<div style="position:absolute;left:68px;top:34px;width:270px;font-size:14px;line-height:20px">Your mood was <b>0.8 points higher</b> on the day after an evening break.</div>',
    '<div style="position:absolute;left:68px;top:34px;width:270px;font-size:14px;line-height:20px">Your mood was <b>0.8 points higher</b> on the day after an evening break.</div>\n    <div style="position:absolute;left:68px;top:78px;width:270px;font-size:12px;color:#585C78">4 days vs 6 days · a pattern, not proof</div>', "F9 insight says how much data, and that it's not proof")
rep('<div class="card" style="position:absolute;left:20px;top:592px;width:353px;height:88px">', '<div class="card" style="position:absolute;left:20px;top:592px;width:353px;height:102px">', "F9 insight card taller")
rep('<div id="badges" style="position:absolute;left:20px;top:690px;', '<div id="badges" style="position:absolute;left:20px;top:702px;', "F9 badges down")
rep('<div style="position:absolute;left:18px;top:130px;width:320px;font-size:12px;line-height:16px;color:#2D6A4F">Missed a day? The plant rests. It never dies.</div>',
    '<div style="position:absolute;left:18px;top:130px;width:320px;font-size:12px;line-height:16px;color:#2D6A4F">Blue is today. Dashed is a rest day: the plant never dies.</div>', "F14 dot legend")

# F10: apps shouldn't close themselves (Apple HIG)
rep('<div class="btn" data-go="s01" style="position:absolute;left:20px;top:176px;width:313px">Close MindPatch</div>',
    '<div class="btn" data-go="s01" style="position:absolute;left:20px;top:176px;width:313px">Done for tonight</div>', "F10 'Close MindPatch' -> 'Done for tonight'")

# N7: iteration 1 shortened the helpline button to just '14416' (no verb)
rep('stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8.1 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>14416</div>',
    'stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8.1 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>Call 14416</div>', "N7 helpline button says 'Call' again")

# version label on the start screen
rep('Clickable hi-fi prototype · Stage 3</div>', 'Clickable hi-fi prototype · v1.2, after testing</div>', "version label")

open(P, "w", encoding="utf-8").write(s)
print(len(log), "changes:", *log, sep="\n  ")
