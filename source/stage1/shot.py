# Run from the repo root: python3 source/stage1/shot.py
import os as _os
import asyncio
from playwright.async_api import async_playwright
names={'b1':'research-overview','b2':'behaviour-science','b3':'app-evaluation','b4':'personas-empathy-maps','b5':'journey-maps','b6':'define-problem','b7':'mood-board'}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1920,'height':1000},device_scale_factor=1.5)
        await pg.goto('file://'+_os.path.abspath('source/stage1/boards.html')); await pg.wait_for_timeout(600)
        for k,v in names.items(): await pg.locator('#'+k).screenshot(path=f'assets/stage1/{v}.png')
        await b.close()
asyncio.run(main())
