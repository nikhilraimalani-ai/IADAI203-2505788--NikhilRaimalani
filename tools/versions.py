import asyncio, os
from playwright.async_api import async_playwright
BASE = "file://" + os.path.abspath("app/index.html")
os.makedirs("out/ver", exist_ok=True)
async def setmood(pg, v):
    await pg.evaluate(f"()=>{{const s=document.querySelector('#mslider');s.value={v};s.dispatchEvent(new Event('input'));s.dispatchEvent(new Event('change'))}}")
async def run(v):
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": 1440, "height": 920}, device_scale_factor=2)
        await pg.goto(f"{BASE}?v={v}"); await pg.evaluate("document.fonts.ready")
        ph = pg.locator(".phone"); sh = lambda n: ph.screenshot(path=f"out/ver/{n}-v{v}.png")
        await pg.locator("[data-jump=mood]").click(); await pg.wait_for_timeout(300); await setmood(pg, 2)
        await pg.locator("#app [data-tag=Stressed]").click(); await pg.wait_for_timeout(300); await sh("mood")
        await pg.locator("#mnext").click(); await pg.wait_for_timeout(300); await sh("screen")
        await pg.locator("#app [data-act=plan]").click(); await pg.wait_for_timeout(2900); await sh("plan")
        await pg.locator("#app .view").evaluate("v=>v.scrollTop=330"); await pg.wait_for_timeout(300); await sh("plan-scroll")
        await pg.locator("#app .view").evaluate("v=>v.scrollTop=0")
        await pg.locator("#app [data-act=skip]").first.click(); await pg.wait_for_timeout(2700); await pg.locator("#app .view").evaluate("v=>v.scrollTop=330"); await pg.wait_for_timeout(300); await sh("plan-skipped")
        await pg.locator("#app .nav [data-go=habits]").click(); await pg.wait_for_timeout(400); await sh("habits")
        await pg.locator("#app .nav [data-go=you]").click(); await pg.wait_for_timeout(400); await sh("you")
        await pg.locator("#app .nav [data-go=journal]").click(); await pg.wait_for_timeout(400); await sh("journal")
        await b.close()
async def main():
    for v in ["1.0", "1.1", "1.2"]: await run(v)
asyncio.run(main())
