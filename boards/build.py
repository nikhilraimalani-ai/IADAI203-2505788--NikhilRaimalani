"""python3 build.py [module ...]  -> boards/<name>.html and ../../out/boards/<name>.png"""
import sys, os, asyncio, importlib
from playwright.async_api import async_playwright
mods = sys.argv[1:] or ["s1", "s2", "s3", "s4", "s5"]
pages = {}
for m in mods:
    for k, f in importlib.import_module(m).BOARDS.items():
        open(f"{k}.html", "w").write(f()); pages[k] = f"{k}.html"
OUT = "../../out/boards"; os.makedirs(OUT, exist_ok=True)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": 1920, "height": 1080}, device_scale_factor=1.5)
        errs = []; pg.on("pageerror", lambda e: errs.append(str(e)))
        for k, f in pages.items():
            await pg.goto("file://" + os.path.abspath(f)); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(300)
            await pg.locator(".board").screenshot(path=f"{OUT}/{k}.png")
            h = await pg.evaluate("document.querySelector('.board').offsetHeight"); print(k, h)
        if errs: print("ERR", errs)
        await b.close()
asyncio.run(main())
