"""
Iteration 1 (v1.0 -> v1.1): fixes for the round-1 findings.
Every change is an exact text replacement on screens.html, and each one names the finding it fixes.
"""
import re, sys
import sys
P = sys.argv[1] if len(sys.argv) > 1 else "screens.html"   # the screens file to change in place
s = open(P, encoding="utf-8").read()
log = []


def rep(old, new, fid, count=1):
    global s
    n = s.count(old)
    assert n == count, f"{fid}: expected {count}, found {n}: {old[:80]}"
    s = s.replace(old, new)
    log.append(fid)


def section(sid):
    i = s.index(f'<section class="screen" id="{sid}"')
    j = s.index("</section>", i) + len("</section>")
    return i, j


def replace_section(sid, html, fid):
    global s
    i, j = section(sid)
    s = s[:i] + html.strip() + s[j:]
    log.append(fid)


# ---------- A: accessibility (axe-core + pixel contrast + tap targets) ----------
rep(".tab .ti{width:68px;height:48px;display:flex;flex-direction:column;align-items:center;gap:3px;font-size:11px;font-weight:600;color:#8D8BA3}",
    ".tab .ti{width:68px;height:48px;display:flex;flex-direction:column;align-items:center;gap:3px;font-size:11px;font-weight:600;color:#626279}", "A1 tab labels 3.3:1")
rep(".btn.sm{height:40px;", ".btn.sm{height:44px;", "T1 small buttons 40 -> 44")
rep(".chip{display:inline-flex;align-items:center;height:36px;", ".chip{display:inline-flex;align-items:center;height:44px;", "T3 chips 36 -> 44")
# subtle grey on the sunken beige fails (4.3:1): mood-scale labels and the tip label
s, n = re.subn(r'(<div class="over" style="font-size:)10px(">Tip of the day)', r"\g<1>11px;color:#585C78\2", s); assert n == 1; log.append("A2 tip label")
cnt = s.count("color:#6E6D86\">Very low")
s = re.sub(r'color:#6E6D86">(Very low|Low|Okay|Good|Great)<', r'color:#585C78">\1<', s); log.append("A2 mood-scale labels")
# journal sheet: placeholder and line numbers on peach
rep('<span style="font-size:15px;color:#A79A8C">Something you noticed…</span>', '<span style="font-size:15px;color:#7A6352">Something you noticed…</span>', "A4 placeholder 2.4:1")
rep('font-weight:700;color:#C07C4F">', 'font-weight:700;color:#9C4A1F">', "A4 line numbers 2.9:1", count=3)
# journal sheet: Cancel 50x20 and Save 60x32 -> 44 high tap areas
rep('<div data-go="s11" style="position:absolute;left:20px;top:28px;font-size:15px;font-weight:600;color:#585C78">Cancel</div>',
    '<div data-go="s11" style="position:absolute;left:8px;top:16px;height:44px;padding:0 12px;display:flex;align-items:center;font-size:15px;font-weight:600;color:#585C78">Cancel</div>', "T2 Cancel target")
rep('<div data-go="s11" style="position:absolute;right:20px;top:22px;height:32px;padding:0 14px;border-radius:16px;background:#4547B8;color:#fff;font-size:14px;font-weight:700;display:flex;align-items:center">Save</div>',
    '<div data-go="s11" style="position:absolute;right:14px;top:16px;height:44px;padding:0 6px;display:flex;align-items:center"><div style="height:34px;padding:0 16px;border-radius:17px;background:#4547B8;color:#fff;font-size:14px;font-weight:700;display:flex;align-items:center">Save</div></div>', "T2 Save target")
# break screen: "Skip to the end" link 40 -> 44
rep('<div data-go="s09" style="position:absolute;left:20px;top:768px;width:353px;height:40px;', '<div data-go="s09" style="position:absolute;left:20px;top:766px;width:353px;height:44px;', "T1 skip link")
# journal: New button 40 -> 44, calendar numbers 9px -> 11px
rep('<div data-go="s10" style="position:absolute;right:20px;top:76px;height:40px;padding:0 16px;border-radius:20px;', '<div data-go="s10" style="position:absolute;right:20px;top:74px;height:44px;padding:0 16px;border-radius:22px;', "T1 New button")
rep('<div style="font-size:9px;color:#6E6D86">${d}</div>', '<div style="font-size:11px;color:#585C78">${d}</div>', "S1 calendar numbers 9px")
# locked badges faded the label too (3.1:1): fade only the icon
rep("""B.innerHTML=bs.map(([e,l,on,bg])=>`<div style="width:80px;display:flex;flex-direction:column;align-items:center;gap:4px;opacity:${on?1:.5}"><div style="width:52px;height:52px;border-radius:16px;background:${on?bg:'#F3EEE4'};display:flex;align-items:center;justify-content:center;font-size:24px">${on?e:'🔒'}</div><div style="font-size:11px;font-weight:600;text-align:center;line-height:13px">${l}</div></div>`).join('');""",
    """B.innerHTML=bs.map(([e,l,on,bg])=>`<div style="width:80px;display:flex;flex-direction:column;align-items:center;gap:4px"><div style="width:44px;height:44px;border-radius:14px;background:${on?bg:'#F3EEE4'};display:flex;align-items:center;justify-content:center;font-size:21px;opacity:${on?1:.55}">${on?e:'🔒'}</div><div style="font-size:11px;font-weight:600;text-align:center;line-height:13px;color:${on?'#1C1F3B':'#585C78'}">${l}</div></div>`).join('');""", "A3 locked badge labels")

# ---------- H1: Home showed a plan before the check-in, and a 4 pm mood the planner never uses ----------
i, j = section("s02")
old = s[i:j]
tiles = old[old.index("<!-- tiles -->"):old.index("<!-- tonight's plan -->")]
tiles = tiles.replace('top:354px;width:353px;display:grid', 'top:302px;width:353px;display:grid')
tiles = tiles.replace('<div style="position:absolute;left:14px;top:69px;font-size:12px;color:#585C78">2/5 at 4 pm</div>',
                      '<div style="position:absolute;left:14px;top:69px;font-size:12px;color:#585C78">2/5 at 9:41 pm</div>')
tiles = tiles.replace("height:92px;border-radius:20px", "height:86px;border-radius:20px")
tiles = tiles.replace("top:50px;font-size:15px", "top:46px;font-size:15px").replace("top:69px;font-size:12px", "top:64px;font-size:12px")
assert "2/5 at 9:41 pm" in tiles
new_home = f'''<section class="screen" id="s02" data-title="02 · Home (Today)">
  <div data-sb="dark"></div>
  <div style="position:absolute;left:20px;top:66px;width:280px"><div class="cap" style="font-size:13px;font-weight:500">Monday, 7 December</div><div class="h1" style="margin-top:2px">Good evening, Aanya</div></div>
  <div data-go="s14" style="position:absolute;right:20px;top:70px;width:44px;height:44px;border-radius:22px;background:#2D6A4F;color:#fff;font-weight:700;font-size:17px;display:flex;align-items:center;justify-content:center">A</div>
  <!-- check-in done -->
  <div style="position:absolute;left:20px;top:134px;width:353px;height:154px;border-radius:24px;background:linear-gradient(135deg,#E4E3FB 0%,#E1ECF8 100%)">
    <div class="row" style="position:absolute;left:20px;top:18px;gap:6px"><div style="width:18px;height:18px;border-radius:9px;background:#2D6A4F;display:flex;align-items:center;justify-content:center"><svg width="11" height="11" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"><path d="M5 12.5l4.5 4.5L19 7.5"/></svg></div><div class="over" style="color:#2D6A4F">Checked in at 9:41 pm</div></div>
    <div class="h2" style="position:absolute;left:20px;top:44px;width:250px">Your plan is ready</div>
    <div style="position:absolute;left:20px;top:76px;width:250px;font-size:13px;line-height:18px;color:#585C78">Next: a 20-min break at 9:45 pm.</div>
    <svg style="position:absolute;right:16px;top:16px" width="72" height="72" viewBox="0 0 80 80"><path d="M52 12a28 28 0 1 0 16 46A24 24 0 0 1 52 12z" fill="#FFF3D6"/><circle cx="18" cy="16" r="2" fill="#4547B8" opacity=".45"/><circle cx="70" cy="10" r="1.6" fill="#4547B8" opacity=".45"/><circle cx="74" cy="72" r="1.8" fill="#4547B8" opacity=".45"/></svg>
  </div>
  <div class="btn sm" data-go="s06" style="position:absolute;left:40px;top:228px;width:176px">See tonight's plan</div>
  {tiles.strip()}
  <!-- tonight's plan -->
  <div class="card" data-go="s06" style="position:absolute;left:20px;top:498px;width:353px;height:146px">
    <div class="h3" style="position:absolute;left:18px;top:16px">Tonight's plan</div>
    <div class="pill" style="position:absolute;right:16px;top:14px;background:#ECECFC;color:#4547B8">✦ AI</div>
    <div style="position:absolute;left:18px;top:52px;width:317px;height:22px" class="row"><div style="width:8px;height:8px;border-radius:4px;background:#4547B8;margin-right:10px"></div><div style="font-size:14px;flex:1">20-min phone-free break</div><div style="font-size:13px;font-weight:700;color:#4547B8">9:45 pm</div></div>
    <div style="position:absolute;left:18px;top:80px;width:317px;height:22px" class="row"><div style="width:8px;height:8px;border-radius:4px;border:2px solid #B4B3F2;margin-right:10px"></div><div style="font-size:14px;flex:1">No-scroll IA block, 40 min</div><div style="font-size:13px;font-weight:700;color:#4547B8">10:05 pm</div></div>
    <div style="position:absolute;left:18px;top:108px;width:317px;height:22px" class="row"><div style="width:8px;height:8px;border-radius:4px;border:2px solid #B4B3F2;margin-right:10px"></div><div style="font-size:14px;flex:1">Wind-down, phone on charger</div><div style="font-size:13px;font-weight:700;color:#4547B8">10:45 pm</div></div>
  </div>
  <!-- tip -->
  <div data-go="s13" style="position:absolute;left:20px;top:656px;width:353px;height:60px;border-radius:18px;background:#F3EEE4" class="row">
    <div style="margin-left:14px;width:32px;height:32px;border-radius:10px;background:#FFF6E4;display:flex;align-items:center;justify-content:center;font-size:17px">💡</div>
    <div style="margin-left:12px;flex:1"><div class="over" style="font-size:11px;color:#585C78">Tip of the day</div><div style="font-size:14px;font-weight:600;margin-top:1px">The 20-20-20 rule for tired eyes</div></div>
    <svg style="margin-right:14px" width="18" height="18" viewBox="0 0 24 24" fill="none" stroke="#585C78" stroke-width="2.2" stroke-linecap="round"><path d="M9 6l6 6-6 6"/></svg>
  </div>
  <div data-tab="today"></div>
  <div class="hi"></div>
</section>'''
s = s[:i] + new_home + s[j:]
log.append("H1 Home after check-in: plan matches the engine, mood from the check-in")

# ---------- H2: break ideas could not be ticked, so learning (L1) had nothing to learn from ----------
rep('<div class="sheet" style="height:470px">\n    <div class="grab"></div>\n    <svg style="position:absolute;left:146px;top:30px" width="100" height="112" viewBox="0 0 96 110">',
    '<div class="sheet" style="height:496px">\n    <div class="grab"></div>\n    <svg style="position:absolute;left:161px;top:22px" width="72" height="82" viewBox="0 0 96 110">', "H2 reward sheet: room for ticks")
rep('<div style="position:absolute;left:0;top:154px;width:393px;text-align:center;font-size:24px;font-weight:700;letter-spacing:-.3px">Break done. Nice one.</div>\n    <div style="position:absolute;left:40px;top:190px;width:313px;text-align:center;font-size:15px;line-height:22px;color:#585C78">Your plant grew a new leaf. That\'s 20 minutes your phone didn\'t get.</div>\n    <div class="row" style="position:absolute;left:0;top:252px;',
    '''<div style="position:absolute;left:0;top:112px;width:393px;text-align:center;font-size:24px;font-weight:700;letter-spacing:-.3px">Break done. Nice one.</div>
    <div style="position:absolute;left:40px;top:146px;width:313px;text-align:center;font-size:15px;line-height:22px;color:#585C78">Your plant grew a new leaf. That's 20 minutes your phone didn't get.</div>
    <div style="position:absolute;left:20px;top:204px;width:353px;font-size:13px;font-weight:700">What did you do? <span style="font-weight:400;color:#585C78">It helps me pick better ideas.</span></div>
    <div class="row" style="position:absolute;left:20px;top:228px;width:353px;gap:5px">
      <div class="chip" style="height:44px;padding:0 9px;font-size:13px;white-space:nowrap;flex:none;background:#ECECFC;border-color:#4547B8;color:#4547B8;font-weight:600">✓ Stretch</div><div class="chip" style="height:44px;padding:0 9px;font-size:13px;white-space:nowrap;flex:none;background:#ECECFC;border-color:#4547B8;color:#4547B8;font-weight:600">✓ Water</div><div class="chip" style="height:44px;padding:0 9px;font-size:13px;white-space:nowrap;flex:none;background:#ECECFC;border-color:#4547B8;color:#4547B8;font-weight:600">✓ Breathing</div><div class="chip" style="height:44px;padding:0 9px;font-size:13px;white-space:nowrap;flex:none;background:#ECECFC;border-color:#4547B8;color:#4547B8;font-weight:600">✓ Window</div>
    </div>
    <div class="row" style="position:absolute;left:0;top:288px;''', "H2 'What did you do?' ticks feed L1")
rep('<div class="btn" data-go="s10" style="position:absolute;left:20px;top:302px;width:353px">Write one good thing</div>\n    <div class="btn sec" data-go="s12" style="position:absolute;left:20px;top:366px;width:353px">See my garden</div>',
    '<div class="btn" data-go="s10" style="position:absolute;left:20px;top:330px;width:353px">Write one good thing</div>\n    <div class="btn sec" data-go="s12" style="position:absolute;left:20px;top:392px;width:353px">See my garden</div>', "H2 reward buttons moved")

# ---------- H3: mood shown by colour alone (WCAG 1.4.1) ----------
faces = ["😞", "😕", "😐", "🙂", "😄"]
for k, col in enumerate(["#CBC6E6", "#B9CDEB", "#BFE0CF", "#D6E8B8", "#F4D58D"]):
    sel = ';border:3px solid #FFFFFF;box-shadow:0 0 0 2.5px #4547B8' if k == 1 else ''
    rep(f'<div style="width:40px;height:40px;border-radius:20px;background:{col}{sel}"></div>',
        f'<div aria-label="mood {k + 1}" style="width:44px;height:44px;border-radius:22px;background:{col}{sel};display:flex;align-items:center;justify-content:center;font-size:21px">{faces[k]}</div>', f"H3 journal mood {k + 1} gets a face")
rep('<span style="font-size:12px;color:#6E6D86">mood of each day</span>',
    '<span class="row" style="gap:3px;font-size:11px;color:#585C78">mood 1<span style="width:9px;height:9px;border-radius:5px;background:#CBC6E6"></span><span style="width:9px;height:9px;border-radius:5px;background:#B9CDEB"></span><span style="width:9px;height:9px;border-radius:5px;background:#BFE0CF"></span><span style="width:9px;height:9px;border-radius:5px;background:#D6E8B8"></span><span style="width:9px;height:9px;border-radius:5px;background:#F4D58D"></span>5</span>',
    "H3 calendar legend")

# ---------- H4 + H5: Me screen had nowhere to set a deadline, social budget or cut-off; habit added without asking ----------
replace_section("s14", '''<section class="screen" id="s14" data-title="14 · Me: privacy & settings">
  <div data-sb="dark"></div>
  <div style="position:absolute;left:20px;top:66px"><div class="cap" style="font-size:13px;font-weight:500">Me</div><div class="h1" style="margin-top:2px">Settings &amp; privacy</div></div>
  <div class="row" style="position:absolute;left:20px;top:128px;width:353px;height:64px;border-radius:18px;background:#FCEBDD;padding:0 10px 0 16px;justify-content:space-between">
    <div><div style="font-size:14px;font-weight:700">Need to talk to someone?</div><div style="font-size:12px;line-height:16px;color:#585C78">Tele MANAS, free and 24/7.<br>MindPatch isn't therapy.</div></div>
    <div role="button" class="row" style="height:44px;padding:0 14px;border-radius:22px;background:#9C4A1F;color:#fff;font-size:14px;font-weight:700;gap:6px;flex:none"><svg width="15" height="15" viewBox="0 0 24 24" fill="none" stroke="#FFFFFF" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8.1 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.4c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>14416</div>
  </div>
  <div class="card" style="position:absolute;left:20px;top:204px;width:353px;height:300px">
    <div class="over" style="position:absolute;left:16px;top:12px;color:#585C78">Your week · tap to change</div>
    <div id="week" style="position:absolute;left:16px;top:32px;width:321px"></div>
  </div>
  <div class="card" style="position:absolute;left:20px;top:516px;width:353px;height:232px">
    <div class="over" style="position:absolute;left:16px;top:12px;color:#585C78">Your data · stays on this phone</div>
    <div id="toggles" style="position:absolute;left:16px;top:32px;width:321px"></div>
  </div>
  <div data-tab="me"></div>
  <div class="hi"></div>
</section>''', "H4 Me: deadlines, social budget, cut-off; learning visible; helpline first")
rep("""const T=document.getElementById('toggles'); if(T){const ts=[['Read screen time','Totals per app category only',1],['Journal on this phone only','Never uploaded',1],['Pause card for chosen apps','Instagram, YouTube',1],['Share a weekly summary','Off. You decide who, if anyone',0]];""",
    """const W=document.getElementById('week'); if(W){const ws=[['Study blocks','Mon to Fri, 6 to 9 pm'],['Sleep goal','11:45 pm'],['Quiet hours','11:30 pm to 7 am'],['Deadlines','IA · Fri 11 Dec'],['Social budget','30 min a day'],['Cut-off time','Off']];
  W.innerHTML=ws.map(([l,v],i)=>`<div class="row" style="height:44px;justify-content:space-between;${i<5?'border-bottom:1px solid #ECE6DA;':''}"><span style="font-size:15px">${l}</span><span class="row" style="gap:6px;font-size:14px;color:#585C78">${v}<svg width="14" height="14" viewBox="0 0 24 24" fill="none" stroke="#585C78" stroke-width="2.4" stroke-linecap="round"><path d="M9 6l6 6-6 6"/></svg></span></div>`).join('');}
 const T=document.getElementById('toggles'); if(T){const ts=[['Read screen time','Totals per app category only',1],['Pause card for chosen apps','Instagram, YouTube',1],['Share a weekly summary','Off. You decide who, if anyone',0],['What MindPatch has learned','Break ideas, check-in time · Reset',2]];""", "H4 week rows data")
rep("""T.innerHTML=ts.map(([l,s,on],i)=>`<div class="row" style="height:46px;justify-content:space-between;${i<3?'border-bottom:1px solid #ECE6DA;':''}"><div><div style="font-size:15px">${l}</div><div style="font-size:12px;color:#6E6D86">${s}</div></div><div style="width:51px;height:31px;border-radius:16px;background:${on?'#2D6A4F':'#D9D1C2'};position:relative;flex:none"><div style="position:absolute;top:2px;left:${on?22:2}px;width:27px;height:27px;border-radius:14px;background:#FFFFFF;box-shadow:0 2px 4px rgba(0,0,0,.15)"></div></div></div>`).join('');}""",
    """T.innerHTML=ts.map(([l,s,on],i)=>`<div class="row" style="height:48px;justify-content:space-between;${i<3?'border-bottom:1px solid #ECE6DA;':''}"><div><div style="font-size:15px">${l}</div><div style="font-size:12px;color:#585C78">${s}</div></div>${on===2?'<svg width="16" height="16" viewBox="0 0 24 24" fill="none" stroke="#585C78" stroke-width="2.4" stroke-linecap="round"><path d="M9 6l6 6-6 6"/></svg>':`<div style="width:51px;height:31px;border-radius:16px;background:${on?'#2D6A4F':'#8E8A80'};position:relative;flex:none"><div style="position:absolute;top:2px;left:${on?22:2}px;width:27px;height:27px;border-radius:14px;background:#FFFFFF;box-shadow:0 2px 4px rgba(0,0,0,.15)"></div></div>`}</div>`).join('');}""", "H4 toggles + learned row; off-switch contrast")

# Garden: suggested habit needs consent (Add / No thanks), rows 44 high, re-laid out to fit
i, j = section("s12")
g = s[i:j]
g = g.replace('top:134px;width:353px;height:184px;border-radius:24px', 'top:130px;width:353px;height:156px;border-radius:24px')
g = g.replace('<svg style="position:absolute;left:14px;top:20px" width="110" height="126" viewBox="0 0 96 110">', '<svg style="position:absolute;left:18px;top:14px" width="96" height="110" viewBox="0 0 96 110">')
g = g.replace('left:138px;top:22px;font-size:13px', 'left:138px;top:16px;font-size:13px').replace('left:138px;top:40px;font-size:30px', 'left:138px;top:32px;font-size:30px')
g = g.replace('<div id="days" style="position:absolute;left:138px;top:86px;', '<div id="days" style="position:absolute;left:138px;top:74px;')
g = g.replace('<div style="position:absolute;left:138px;top:146px;width:200px;font-size:11px;line-height:14px;color:#2D6A4F">Missed a day? The plant rests. It never dies.</div>',
              '<div style="position:absolute;left:18px;top:130px;width:320px;font-size:12px;line-height:16px;color:#2D6A4F">Missed a day? The plant rests. It never dies.</div>')
g = g.replace('<div class="card" style="position:absolute;left:20px;top:330px;width:353px;height:232px">', '<div class="card" style="position:absolute;left:20px;top:296px;width:353px;height:286px">')
g = g.replace('<span style="font-size:12px;color:#6E6D86">3 of 5 done</span>', '<span style="font-size:12px;color:#585C78">3 of 4 done</span>')
g = g.replace('<div id="habits" style="position:absolute;left:18px;top:46px;width:317px"></div>', '''<div id="habits" style="position:absolute;left:18px;top:42px;width:317px"></div>
    <div style="position:absolute;left:12px;top:222px;width:329px;height:54px;border-radius:14px;background:#F3EEE4" class="row">
      <div style="margin-left:12px;flex:1;min-width:0"><div style="font-size:13px;font-weight:700;white-space:nowrap">Phone outside the bedroom?</div><div style="font-size:12px;color:#585C78;white-space:nowrap">Late nights: 3 of the last 5</div></div>
      <div style="height:44px;padding:0 8px;display:flex;align-items:center;font-size:13px;font-weight:600;color:#585C78;white-space:nowrap;flex:none" role="button">Not now</div><div class="btn sm" style="width:auto;padding:0 14px;margin-right:6px;font-size:14px;flex:none" role="button">Add</div>
    </div>''')
g = g.replace('<div class="card" style="position:absolute;left:20px;top:574px;width:353px;height:90px">', '<div class="card" style="position:absolute;left:20px;top:592px;width:353px;height:88px">')
g = g.replace('<div id="badges" style="position:absolute;left:20px;top:678px;', '<div id="badges" style="position:absolute;left:20px;top:690px;')
s = s[:i] + g + s[j:]
log.append("H5 suggested habit asks first (Add / No thanks); garden re-laid out")
rep("""const hs=[['No phone for the first 30 min',1,'6 of 14'],['Mood check-in',1,'13 of 14'],['One detox break',1,'7 of 14'],['Write one good thing',0,'3 of 14'],['Phone outside the bedroom',0,'new']];""",
    """const hs=[['No phone for the first 30 min',1,'6 of 14'],['Mood check-in',1,'13 of 14'],['One detox break',1,'7 of 14'],['Write one good thing',0,'3 of 14']];""", "H5 habit list")
rep("""H.innerHTML=hs.map(([l,d,s],i)=>`<div class="row" style="height:36px;gap:12px;${i<4?'border-bottom:1px solid #ECE6DA;':''}margin-bottom:0">""",
    """H.innerHTML=hs.map(([l,d,s],i)=>`<div class="row" style="height:44px;gap:12px;${i<3?'border-bottom:1px solid #ECE6DA;':''}margin-bottom:0">""", "T4 habit rows 36 -> 44")
rep("""<div style="font-size:12px;color:#6E6D86">${s}</div></div>`).join('');}""", """<div style="font-size:12px;color:#585C78">${s}</div></div>`).join('');}""", "A2 habit counts")

# lock screen + start screen: light text on the pale end of the gradient
rep('<div style="position:absolute;left:0;top:730px;width:393px;text-align:center;color:#FFF3E8;font-size:13px">Tap a notification to open MindPatch</div>',
    '<div style="position:absolute;left:76px;top:724px;width:241px;height:30px;border-radius:15px;background:rgba(28,31,59,.55);display:flex;align-items:center;justify-content:center;color:#FFFFFF;font-size:13px">Tap a notification to open MindPatch</div>', "A5 lock-screen hint on a dark pill")
rep('<div style="position:absolute;left:40px;top:676px;width:313px;text-align:center;color:#C9CBF6;font-size:12px;line-height:17px">',
    '<div style="position:absolute;left:52px;top:672px;width:289px;padding:6px 0;border-radius:14px;background:rgba(28,31,59,.42);text-align:center;color:#FFFFFF;font-size:12px;line-height:17px">', "A5 start-screen footer on a dark pill")
rep(".over{font-size:11px;font-weight:700;letter-spacing:.8px;text-transform:uppercase;color:var(--subtle)}",
    ".over{font-size:11px;font-weight:700;letter-spacing:.8px;text-transform:uppercase;color:#585C78}", "A6 small caps labels 4.3:1 on tinted cards")
open(P, "w", encoding="utf-8").write(s)
print(len(log), "changes:", *log, sep="\n  ")
