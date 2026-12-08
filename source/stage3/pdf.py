import os as _os
import asyncio
from playwright.async_api import async_playwright
JS=r'''()=>{
 const wall=document.getElementById('wall'); wall.style.cssText='display:block;padding:0;width:393px;gap:0';
 document.body.style.background='#FFFFFF';
 const st=document.createElement('style'); st.textContent='@page{size:393px 852px;margin:0} .screen{page-break-after:always;break-after:page} a.hot{position:absolute;display:block;z-index:99}'; document.head.appendChild(st);
 document.querySelectorAll('.screen').forEach(scr=>{const R=scr.getBoundingClientRect();
   scr.querySelectorAll('[data-go]').forEach(el=>{const r=el.getBoundingClientRect();const a=document.createElement('a');a.className='hot';a.href='#'+el.dataset.go;
     a.style.left=(r.left-R.left)+'px';a.style.top=(r.top-R.top)+'px';a.style.width=r.width+'px';a.style.height=r.height+'px';scr.appendChild(a);});});
}'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(); pg=await b.new_page(viewport={'width':393,'height':852})
        await pg.goto('file://'+_os.path.abspath('screens.html')); await pg.wait_for_timeout(600)
        await pg.evaluate(JS); await pg.wait_for_timeout(200)
        await pg.pdf(path='../../prototype/MindPatch-Stage3-Prototype-clickable.pdf',width='393px',height='852px',print_background=True)
        await b.close()
asyncio.run(main())
