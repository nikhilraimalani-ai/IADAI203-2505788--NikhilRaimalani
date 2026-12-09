"""Build the clickable Canva deck: one slide per screen (v1.2), invisible hotspots link slides together."""
import asyncio, os, json
from playwright.async_api import async_playwright
from pptx import Presentation
from pptx.util import Emu
from pptx.dml.color import RGBColor
from pptx.oxml.ns import qn
from lxml import etree
BASE = "file://" + os.path.abspath("app/index.html") + "?v=1.2"
OUT = "out/deck"; os.makedirs(OUT, exist_ok=True)
NAV = {"Today": "home", "Plan": "plan", "Journal": "journal", "Habits": "habits", "You": "you"}
# slide key -> list of (selector, target slide key)
SLIDES = []
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": 1440, "height": 920}, device_scale_factor=3)
        await pg.goto(BASE); await pg.evaluate("document.fonts.ready")
        scr = pg.locator("#app")
        async def cap(key, links, prep=None):
            if prep: await prep()
            await pg.wait_for_timeout(500)
            box = await scr.bounding_box()
            await scr.screenshot(path=f"{OUT}/{key}.png")
            hs = []
            for sel, go in links:
                els = pg.locator("#app " + sel)
                if await els.count() == 0: print("MISSING", key, sel); continue
                r = await els.first.bounding_box()
                if not r: print("HIDDEN", key, sel); continue
                hs.append({"x": (r["x"] - box["x"]) / box["width"], "y": (r["y"] - box["y"]) / box["height"], "w": r["width"] / box["width"], "h": r["height"] / box["height"], "go": go})
            SLIDES.append({"key": key, "hs": hs})
        nav = lambda: [(f'.nav button[aria-label="{l}"]', k) for l, k in NAV.items()]
        J = lambda k: pg.locator(f"[data-jump={k}]").click()
        await cap("splash", [("[data-go=lock]", "lock")], lambda: J("splash"))
        await cap("lock", [(".notif[data-go=mood]", "mood"), (".notif[data-go=break-quick]", "break")], lambda: J("lock"))
        await J("mood")
        await cap("mood", [(".slider", "mood-set"), ("[data-back]", "home")])
        async def m2():
            await pg.evaluate("()=>{const s=document.querySelector('#mslider');s.value=2;s.dispatchEvent(new Event('input'));s.dispatchEvent(new Event('change'))}")
            await pg.locator("#app [data-tag=Stressed]").click(); await pg.locator("#app [data-tag=Exams]").click()
        await cap("mood-set", [("#mnext", "screen"), ("[data-back]", "home")], m2)
        await pg.locator("#mnext").click()
        await cap("screen", [("[data-act=plan]", "plan"), ("[data-st=man]", "screen-man"), ("[data-back]", "mood-set")])
        await cap("screen-man", [("[data-act=plan]", "plan"), ("[data-st=sync]", "screen"), ("[data-back]", "mood-set")], lambda: pg.locator("#app [data-st=man]").click())
        await pg.locator("#app [data-st=sync]").click(); await pg.locator("#app [data-act=plan]").click(); await pg.wait_for_timeout(2800)
        await cap("plan", [("[data-act=startbreak]", "break"), ("[data-go=learn]", "learn"), ("[data-back]", "home")] + nav())
        await cap("plan-2", [("[data-act=startbreak]", "break"), ("[data-act=focus]", "plan-2"), ("[data-go=journal]", "journal")] + nav(), lambda: pg.locator("#app .view").evaluate("v=>v.scrollTop=420"))
        await pg.locator("#app .view").evaluate("v=>v.scrollTop=0"); await pg.locator("#app [data-act=startbreak]").click(); await pg.wait_for_timeout(1300)
        async def tk():
            await pg.locator("#app [data-tick=walk]").click(); await pg.locator("#app [data-tick=water]").click()
        await cap("break", [("[data-act=donebreak]", "reward"), ("[data-back]", "plan")], tk)
        await pg.locator("#app [data-act=donebreak]").click(); await pg.wait_for_timeout(2600)
        await cap("reward", [("[data-go=plan]", "home")])
        await pg.locator("#app [data-go=plan]").click(); await pg.wait_for_timeout(400)
        await cap("home", [("[data-go=plan]", "plan"), ("button[data-go=screen]", "screen"), ("button[data-go=tips]", "tips"), ("button[data-go=journal]", "journal"), ("[data-go=you]", "you")] + nav(), lambda: J("home"))
        async def jw():
            await pg.locator("#app .nav [data-go=journal]").click(); await pg.fill("#jtext", "Mum packed my favourite lunch and I finished two past papers."); await pg.locator("#app [data-js='⭐']").click()
        await cap("journal", [("[data-act=savej]", "journal-saved")] + nav(), jw)
        async def js():
            await pg.locator("#app [data-act=savej]").click(); await pg.wait_for_timeout(2600); await pg.locator("#app .view").evaluate("v=>v.scrollTop=560")
        await cap("journal-saved", nav(), js)
        await cap("habits", [("[data-habit=walk]", "habits-done"), ("[data-act=addhabit]", "habits-add")] + nav(), lambda: pg.locator("#app .nav [data-go=habits]").click())
        async def hd():
            await pg.locator("#app [data-habit=walk]").click(); await pg.wait_for_timeout(2600)
        await cap("habits-done", [("[data-act=addhabit]", "habits-add")] + nav(), hd)
        await cap("habits-add", [(".sheet .btn.ghost", "habits-done"), ("[data-newhabit]", "habits-done")], lambda: pg.locator("#app [data-act=addhabit]").click())
        await pg.locator("#app .sheet .btn.ghost").click()
        await cap("tips", [("[data-act=tipnext]", "tips-2"), ("[data-back]", "home")], lambda: J("tips"))
        await cap("tips-2", [("[data-act=tipnext]", "home"), ("[data-act=tipprev]", "tips"), ("[data-back]", "home")], lambda: pg.locator("#app [data-act=tipnext]").click())
        await cap("learn", [("[data-back]", "plan")], lambda: J("learn"))
        await cap("you", [("[data-go=learn]", "learn"), ("[data-go=tips]", "tips")] + nav(), lambda: J("you"))
        await b.close()
    json.dump(SLIDES, open(f"{OUT}/slides.json", "w"), indent=1)
asyncio.run(main())

W, H = 390, 844
prs = Presentation(); prs.slide_width = Emu(W * 9525); prs.slide_height = Emu(H * 9525)
blank = prs.slide_layouts[6]
order = [s["key"] for s in SLIDES]
objs = {}
for s in SLIDES:
    sl = prs.slides.add_slide(blank); objs[s["key"]] = sl
    sl.shapes.add_picture(f"{OUT}/{s['key']}.png", 0, 0, prs.slide_width, prs.slide_height)
for s in SLIDES:
    sl = objs[s["key"]]
    for h in s["hs"]:
        if h["go"] not in objs: print("no slide", h["go"]); continue
        sh = sl.shapes.add_shape(1, Emu(int(h["x"] * prs.slide_width)), Emu(int(h["y"] * prs.slide_height)), Emu(int(h["w"] * prs.slide_width)), Emu(int(h["h"] * prs.slide_height)))
        sh.fill.solid(); sh.fill.fore_color.rgb = RGBColor(255, 255, 255)
        clr = sh.fill._xPr.find(".//" + qn("a:srgbClr")); al = etree.SubElement(clr, qn("a:alpha")); al.set("val", "1000")
        sh.line.fill.background(); sh.shadow.inherit = False
        sh.click_action.target_slide = objs[h["go"]]
    sl.notes_slide.notes_text_frame.text = f"MindPatch v1.2 · {s['key']}"
prs.save("out/MindPatch-Prototype-v1.2.pptx")
print(len(SLIDES), "slides,", sum(len(s["hs"]) for s in SLIDES), "hotspots")
