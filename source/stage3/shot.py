import os as _os
import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':2240,'height':1000},device_scale_factor=2)
        errs=[]; pg.on('pageerror',lambda e:errs.append(str(e)))
        await pg.goto('file://'+_os.path.abspath('screens.html')); await pg.wait_for_timeout(600)
        ids=await pg.eval_on_selector_all('.screen','els=>els.map(e=>e.id)')
        only=sys.argv[1:] or ids
        for i in ids:
            if i in only: await pg.locator('#'+i).screenshot(path=f'png/{i}.png')
        print(errs, ids)
        await b.close()
asyncio.run(main())
