(screenId)=>{
 const scr=document.getElementById(screenId); const R0=scr.getBoundingClientRect();
 const out=[]; let svgIdx=0;
 const parseColor=c=>{const m=c.match(/rgba?\(([^)]+)\)/); if(!m) return null; const p=m[1].split(',').map(x=>parseFloat(x)); return {r:p[0],g:p[1],b:p[2],a:p.length>3?p[3]:1};};
 const opac=el=>{let o=1;for(let e=el;e&&e!==scr.parentElement;e=e.parentElement){o*=parseFloat(getComputedStyle(e).opacity);}return o;};
 const rel=r=>({x:r.left-R0.left,y:r.top-R0.top,w:r.width,h:r.height});
 function walk(el){
  const cs=getComputedStyle(el); if(cs.display==='none'||cs.visibility==='hidden') return;
  const r=el.getBoundingClientRect(); const o=opac(el);
  if(el.tagName.toLowerCase()==='svg'){ el.setAttribute('data-svgid',screenId+'_'+(svgIdx++)); const cl=el.cloneNode(true);cl.setAttribute('xmlns','http://www.w3.org/2000/svg');cl.removeAttribute('style');cl.removeAttribute('class');cl.setAttribute('width',r.width);cl.setAttribute('height',r.height);if(!cl.getAttribute('viewBox'))cl.setAttribute('viewBox',`0 0 ${r.width} ${r.height}`);out.push({t:'svg',id:el.getAttribute('data-svgid'),...rel(r),o,markup:cl.outerHTML}); return; }
  // box
  const bg=parseColor(cs.backgroundColor); const gi=cs.backgroundImage;
  let grad=null; if(gi&&gi.startsWith('linear-gradient')){const ang=(gi.match(/linear-gradient\((\d+)deg/)||[0,180])[1];const cols=[...gi.matchAll(/rgba?\([^)]+\)\s*([\d.]+%)?/g)].map(m=>({c:parseColor(m[0]),p:m[1]?parseFloat(m[1]):null}));cols.forEach((s,i)=>{if(s.p===null)s.p=cols.length>1?i/(cols.length-1)*100:0});grad={ang:+ang,stops:cols};}
  const bw=parseFloat(cs.borderTopWidth),bc=parseColor(cs.borderTopColor),bs=cs.borderTopStyle;
  const bbw=parseFloat(cs.borderBottomWidth),bbc=parseColor(cs.borderBottomColor),bbs=cs.borderBottomStyle;
  const hasFill=(bg&&bg.a>0)||grad; const hasBorder=bw>0&&bs!=='none'&&bc&&bc.a>0;
  const rad=[cs.borderTopLeftRadius,cs.borderTopRightRadius,cs.borderBottomRightRadius,cs.borderBottomLeftRadius].map(parseFloat);
  const shadow=cs.boxShadow&&cs.boxShadow!=='none';
  if((hasFill||hasBorder)&&r.width>0&&r.height>0) out.push({t:'box',...rel(r),bg,grad,border:hasBorder?{w:bw,c:bc,dash:bs==='dashed'}:null,rad,o,shadow:shadow?cs.boxShadow:null});
  else if(!hasBorder&&bbw>0&&bbs!=='none'&&bbc&&bbc.a>0) out.push({t:'hline',x:r.left-R0.left,y:r.bottom-R0.top-bbw,w:r.width,h:bbw,c:bbc,dash:bbs==='dashed',o});
  // text runs from direct text nodes + inline children
  const direct=[...el.childNodes].some(n=>n.nodeType===3&&n.textContent.trim());
  if(direct){
   const runs=[]; let rect=null;
   const addRect=rr=>{if(!rr||rr.width===0)return; rect=rect?{l:Math.min(rect.l,rr.left),t:Math.min(rect.t,rr.top),r:Math.max(rect.r,rr.right),b:Math.max(rect.b,rr.bottom)}:{l:rr.left,t:rr.top,r:rr.right,b:rr.bottom};};
   const style=s=>({fam:s.fontFamily.split(',')[0].replace(/['"]/g,'').trim(),size:parseFloat(s.fontSize),w:parseInt(s.fontWeight),it:s.fontStyle==='italic',c:parseColor(s.color),ls:parseFloat(s.letterSpacing)||0,up:s.textTransform==='uppercase'});
   for(const n of el.childNodes){
    if(n.nodeType===3){const txt=n.textContent.replace(/\s+/g,' ');if(!txt.trim()&&!runs.length)continue;const rg=document.createRange();rg.selectNodeContents(n);addRect(rg.getBoundingClientRect());runs.push({txt,...style(cs)});}
    else if(n.nodeType===1&&['b','i','span','em','strong','br'].includes(n.tagName.toLowerCase())&&!n.querySelector('svg')&&!n.matches('[style*="background"]')&&!(n.getAttribute('style')||'').includes('width')){
      if(n.tagName.toLowerCase()==='br'){runs.push({txt:'\n',...style(cs)});continue;}
      addRect(n.getBoundingClientRect());runs.push({txt:n.textContent.replace(/\s+/g,' '),...style(getComputedStyle(n))});n.setAttribute('data-consumed','1');}
   }
   // trim
   if(runs.length){runs[0].txt=runs[0].txt.replace(/^\s+/,'');runs[runs.length-1].txt=runs[runs.length-1].txt.replace(/\s+$/,'');}
   if(rect&&runs.some(x=>x.txt.trim())){const lh=parseFloat(cs.lineHeight)||parseFloat(cs.fontSize)*1.25;
     out.push({t:'text',x:rect.l-R0.left,y:rect.t-R0.top,w:rect.r-rect.l,h:rect.b-rect.t,runs,align:cs.textAlign,lh,o,lines:Math.round((rect.b-rect.t)/lh)});}
  }
  for(const c of el.children){ if(c.getAttribute('data-consumed')) continue; walk(c); }
 }
 for(const c of scr.children) walk(c);
 // screen background
 const cs=getComputedStyle(scr); const bgc=parseColor(cs.backgroundColor);
 let grad=null; const gi=cs.backgroundImage; if(gi&&gi.startsWith('linear-gradient')){const ang=(gi.match(/linear-gradient\((\d+)deg/)||[0,180])[1];const cols=[...gi.matchAll(/rgba?\([^)]+\)\s*([\d.]+%)?/g)].map(m=>({c:parseColor(m[0]),p:m[1]?parseFloat(m[1]):null}));cols.forEach((s,i)=>{if(s.p===null)s.p=i/(cols.length-1)*100});grad={ang:+ang,stops:cols};}
 const links=[...scr.querySelectorAll('[data-go]')].map(e=>({...rel(e.getBoundingClientRect()),go:e.dataset.go}));
 return {id:screenId,title:scr.dataset.title,bg:bgc,grad,items:out,links};
}
