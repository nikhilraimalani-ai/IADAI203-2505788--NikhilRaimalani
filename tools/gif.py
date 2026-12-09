"""Record a short demo GIF of the working prototype."""
import asyncio, os, io
from playwright.async_api import async_playwright
from PIL import Image
URL = "file://" + os.path.abspath("app/index.html")
frames = []
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": 1440, "height": 920}, device_scale_factor=1)
        await pg.goto(URL); await pg.evaluate("document.fonts.ready")
        ph = pg.locator(".phone")
        async def snap(ms, wait=350):
            await pg.wait_for_timeout(wait); frames.append((Image.open(io.BytesIO(await ph.screenshot())).convert("RGB"), ms))
        A = lambda s: pg.locator("#app " + s).first.click()
        async def slide(v):
            await pg.evaluate(f"()=>{{const s=document.querySelector('#mslider');s.value={v};s.dispatchEvent(new Event('input'))}}")
        await snap(1400)
        await A("[data-go=lock]"); await snap(1600)
        await A(".notif[data-go=mood]"); await snap(900)
        for v in [3.0, 3.6, 4.3, 5.0, 4.2, 3.4, 2.6, 2.0]:
            await slide(v); await snap(260, 60)
        await pg.evaluate("()=>{const s=document.querySelector('#mslider');s.dispatchEvent(new Event('change'))}")
        await A("[data-tag=Stressed]"); await A("[data-tag=Exams]"); await snap(1100)
        await A("#mnext"); await snap(1300)
        await A("[data-act=plan]"); await snap(1900, 700)
        await pg.locator("#app .view").evaluate("v=>v.scrollTo({top:380,behavior:'instant'})"); await snap(1500)
        await A("[data-act=startbreak]"); await snap(1200, 1200)
        await A("[data-tick=walk]"); await snap(500); await A("[data-tick=water]"); await snap(900)
        await A("[data-act=donebreak]"); await snap(1800, 700)
        await A(".nav [data-go=journal]") if await pg.locator("#app .nav").count() else None
        await pg.locator("[data-jump=journal]").click(); await snap(700)
        txt = "Finished two past papers. Mum made my favourite lunch."
        for k in range(12, len(txt) + 1, 14):
            await pg.fill("#jtext", txt[:k]); await snap(180, 40)
        await pg.fill("#jtext", txt); await A("[data-js='⭐']"); await snap(700)
        await A("[data-act=savej]"); await snap(1600, 300)
        await pg.locator("[data-jump=habits]").click(); await snap(1000)
        await A("[data-habit=walk]"); await snap(1700, 300)
        await b.close()
asyncio.run(main())
W = 300
out = [f.resize((W, int(f.height * W / f.width)), Image.LANCZOS) for f, _ in frames]
pal = [o.quantize(colors=200, method=Image.Quantize.MEDIANCUT, dither=Image.Dither.NONE) for o in out]
pal[0].save("out/mindpatch-demo.gif", save_all=True, append_images=pal[1:], duration=[d for _, d in frames], loop=0, optimize=True)
print(len(frames), "frames", os.path.getsize("out/mindpatch-demo.gif") // 1024, "KB")
