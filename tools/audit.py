"""Accessibility + tap target + text size audit of every screen of the prototype."""
import asyncio, os, json, sys
from playwright.async_api import async_playwright
AXE = open("node_modules/axe-core/axe.min.js").read()
URL = "file://" + os.path.abspath("app/index.html") + (sys.argv[1] if len(sys.argv) > 1 else "")
SCREENS = ["splash", "lock", "home", "mood", "screen", "plan", "break", "reward", "journal", "habits", "tips", "learn", "you"]
JS_TARGETS = """() => { const host=document.querySelector('#app').getBoundingClientRect(); const out=[];
 document.querySelectorAll('#app button, #app input, #app textarea, #app [role=button]').forEach(e=>{const r=e.getBoundingClientRect(); if(!r.width) return;
  if(e.id==='mslider') return; if(r.width<44||r.height<44) out.push({t:(e.getAttribute('aria-label')||e.textContent||'').trim().slice(0,30),w:Math.round(r.width),h:Math.round(r.height)})}); return out;}"""
JS_SMALL = """() => { const out=new Set(); document.querySelectorAll('#app *').forEach(e=>{ if(!e.childNodes.length) return; const own=[...e.childNodes].some(n=>n.nodeType===3&&n.textContent.trim()); if(!own) return; const fs=parseFloat(getComputedStyle(e).fontSize); if(fs<12) out.add(fs+'px: '+e.textContent.trim().slice(0,25))}); return [...out];}"""
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": 1440, "height": 920})
        await pg.goto(URL); await pg.add_script_tag(content=AXE)
        report = {}
        for s in SCREENS:
            await pg.locator(f"[data-jump={s}]").click(); await pg.wait_for_timeout(450)
            if s == "mood": await pg.evaluate("()=>{const s=document.querySelector('#mslider');s.value=2;s.dispatchEvent(new Event('input'))}")
            res = await pg.evaluate("async()=>{const r=await axe.run(document.querySelector('#app'),{runOnly:['wcag2a','wcag2aa','best-practice']});return r.violations.map(v=>({id:v.id,impact:v.impact,n:v.nodes.length,ex:v.nodes.slice(0,3).map(x=>x.target.join(' ')+' :: '+(x.any[0]||x.all[0]||x.none[0]||{message:''}).message.slice(0,140))}))}")
            report[s] = {"axe": res, "targets": await pg.evaluate(JS_TARGETS), "small": await pg.evaluate(JS_SMALL)}
        await b.close()
    tot = {"axe": 0, "targets": 0, "small": 0}
    for s, r in report.items():
        tot["axe"] += sum(v["n"] for v in r["axe"]); tot["targets"] += len(r["targets"]); tot["small"] += len(r["small"])
    json.dump({"totals": tot, "screens": report}, open(sys.argv[2] if len(sys.argv) > 2 else "out/audit.json", "w"), indent=1)
    print(tot)
    for s, r in report.items():
        for v in r["axe"]: print(s, "AXE", v["id"], v["impact"], v["n"], v["ex"][:2])
        if r["targets"]: print(s, "TARGETS", r["targets"][:8])
        if r["small"]: print(s, "SMALL", r["small"][:6])
asyncio.run(main())
