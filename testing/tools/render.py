"""Render every screen of a screens.html version to PNG (2x). Usage: python render.py <screens.html> <outdir>"""
import asyncio, sys, os
from playwright.async_api import async_playwright
async def main(src, out):
    os.makedirs(out, exist_ok=True)
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page(viewport={"width": 2240, "height": 1000}, device_scale_factor=2)
        await pg.goto("file://" + os.path.abspath(src)); await pg.wait_for_timeout(600)
        for i in await pg.eval_on_selector_all(".screen", "els=>els.map(e=>e.id)"):
            await pg.locator("#" + i).screenshot(path=f"{out}/{i}.png")
        await b.close()
asyncio.run(main(sys.argv[1], sys.argv[2]))
