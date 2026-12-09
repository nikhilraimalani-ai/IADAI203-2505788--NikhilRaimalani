"""shot.py page.html out.png [width] [height] [selector]  - render a local HTML file"""
import sys, asyncio, os
from playwright.async_api import async_playwright
async def main(src, dst, w=1200, h=800, sel=None, scale=2):
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": w, "height": h}, device_scale_factor=scale)
        errs=[]; pg.on("pageerror", lambda e: errs.append(str(e))); pg.on("console", lambda m: errs.append(m.text) if m.type=="error" else None)
        await pg.goto("file://" + os.path.abspath(src)); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(500)
        if sel: await pg.locator(sel).screenshot(path=dst)
        else: await pg.screenshot(path=dst, full_page=True)
        if errs: print("ERRORS:", errs)
        await b.close()
a = sys.argv
asyncio.run(main(a[1], a[2], int(a[3]) if len(a) > 3 else 1200, int(a[4]) if len(a) > 4 else 800, a[5] if len(a) > 5 else None))
