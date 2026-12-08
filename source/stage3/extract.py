import os as _os
import asyncio, json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':2240,'height':1000},device_scale_factor=3)
        await pg.goto('file://'+_os.path.abspath('screens.html')); await pg.wait_for_timeout(700)
        js=open('extract.js').read()
        ids=await pg.eval_on_selector_all('.screen','els=>els.map(e=>e.id)')
        data=[]
        import os; os.makedirs('svg',exist_ok=True)
        for i in ids:
            d=await pg.evaluate(js,i); data.append(d)
        # rasterize svgs
        for d in data:
            for it in d['items']:
                if it['t']=='svg':
                    open(f'svg/{it["id"]}.svg','w').write(it['markup'])
                    import subprocess
                    subprocess.run(['rsvg-convert','-z','4','-o',f'svg/{it["id"]}.png',f'svg/{it["id"]}.svg'],check=True)
        json.dump(data,open('extract.json','w'))
        print(len(data),[len(d['items']) for d in data],[len(d['links']) for d in data])
        await b.close()
asyncio.run(main())
