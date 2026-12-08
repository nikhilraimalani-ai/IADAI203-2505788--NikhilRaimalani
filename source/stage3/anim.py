import os as _os
import asyncio, math, imageio.v2 as imageio, numpy as np, io
from PIL import Image
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':2240,'height':1000},device_scale_factor=2)
        await pg.goto('file://'+_os.path.abspath('screens.html')); await pg.wait_for_timeout(500)
        frames=[]; N=96
        for i in range(N):
            t=i/N; s=0.82+0.18*(0.5-0.5*math.cos(2*math.pi*t))
            txt='Breathe in…' if t<0.5 else 'Breathe out…'
            await pg.evaluate("""([s,txt])=>{const b=document.querySelector('#breath');const k=b.children;
              k[0].style.transform=`scale(${s})`;k[1].style.transform=`scale(${0.9+0.1*(s-0.82)/0.18})`;k[4].textContent=txt;}""",[s,txt])
            png=await pg.locator('#s08').screenshot()
            frames.append(Image.open(io.BytesIO(png)).convert('RGB').resize((393*2//2*1,852*2//2*1)))
        await b.close()
    frames[0].save('../../prototype/MindPatch-breathing-break.gif',save_all=True,append_images=frames[1:],duration=83,loop=0,optimize=True)
    w=imageio.get_writer('../../prototype/MindPatch-breathing-break.mp4',fps=12,codec='libx264',quality=8,macro_block_size=None)
    for f in frames: w.append_data(np.array(f.resize((394,852))))
    w.close()
asyncio.run(main())
