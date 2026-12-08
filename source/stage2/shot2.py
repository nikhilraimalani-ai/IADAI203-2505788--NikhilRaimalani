# Run from the repo root: python3 source/stage2/shot2.py
import os as _os
import asyncio
from playwright.async_api import async_playwright
names={'a':'concept-loop-mind-map','b':'scamper','c':'idea-selection','d':'architecture-user-flows','e':'nudge-map'}
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':1920,'height':1000},device_scale_factor=1.5)
        errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file://'+_os.path.abspath('source/stage2/boards2.html')); await pg.wait_for_timeout(600)
        for k,v in names.items(): await pg.locator('#'+k).screenshot(path=f'assets/stage2/{v}.png')
        print(errs); await b.close()
asyncio.run(main())
