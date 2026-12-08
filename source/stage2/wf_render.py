# Run from the repo root: python3 source/stage2/wf_render.py
import json, html
S=json.load(open('source/stage2/wf_spec.json')); W,H=S['W'],S['H']
def svg(els):
    o=[f'<svg width="{W}" height="{H}" viewBox="0 0 {W} {H}" xmlns="http://www.w3.org/2000/svg" font-family="DM Sans">',
       f'<rect x="0" y="0" width="{W}" height="{H}" rx="26" fill="#FFFFFF"/>']
    for e in els:
        if e['t']=='rect':
            st=f' stroke="{e["stroke"]}" stroke-width="{e["sw"]}"' if e['stroke'] else ''
            if e['dash']: st+=' stroke-dasharray="4 3"' if e['stroke'] else ''
            if e['dash'] and not e['stroke']: st=f' stroke="#8C8C8C" stroke-width="1.5" stroke-dasharray="4 3"'
            o.append(f'<rect x="{e["x"]}" y="{e["y"]}" width="{e["w"]}" height="{e["h"]}" rx="{e["r"]}" fill="{e["fill"]}"{st}/>')
        elif e['t']=='circle':
            st=f' stroke="{e["stroke"]}" stroke-width="{e["sw"]}"' if e['stroke'] else ''
            if e['dash']: st+=' stroke-dasharray="3 3"'
            o.append(f'<circle cx="{e["cx"]}" cy="{e["cy"]}" r="{e["r"]}" fill="{e["fill"]}"{st}/>')
        else:
            x=e['x']; anchor='start'
            if e['align']=='center' and e['width']: x=e['x']+e['width']/2; anchor='middle'
            o.append(f'<text x="{x}" y="{e["y"]+e["s"]*0.85}" font-size="{e["s"]}" font-weight="{e["w"]}" fill="{e["c"]}" text-anchor="{anchor}">{html.escape(e["txt"])}</text>')
    o.append(f'<rect x="0.75" y="0.75" width="{W-1.5}" height="{H-1.5}" rx="26" fill="none" stroke="#3A3A3A" stroke-width="1.5"/></svg>')
    return ''.join(o)
cards=''
for s in S['screens']:
    notes=''.join(f'<li><span>{i+1}</span>{html.escape(n)}</li>' for i,n in enumerate(s['notes']))
    cards+=f'<div class="scr"><h3>{html.escape(s["name"])}</h3>{svg(s["els"])}<ol>{notes}</ol></div>'
page=f'''<!DOCTYPE html><html><head><meta charset="utf-8"><style>
*{{box-sizing:border-box;margin:0;padding:0}} body{{font-family:'DM Sans';background:#fff}}
.board{{width:1920px;background:#F4F3F0;padding:64px 72px;background-image:radial-gradient(#D9D6CF 1.2px,transparent 1.2px);background-size:22px 22px}}
.kicker{{font-size:15px;letter-spacing:.14em;text-transform:uppercase;font-weight:700;color:#D2492A}}
h1{{font-family:'Lora',serif;font-size:46px;font-weight:600;color:#1C1F3B;margin:10px 0 8px}} h1 em{{color:#D2492A;font-weight:500}}
.lede{{font-size:19px;color:#585C78;max-width:1200px;line-height:1.5;margin-bottom:36px}}
.grid{{display:grid;grid-template-columns:repeat(5,1fr);gap:40px 34px}}
.scr h3{{font-size:15px;font-weight:700;color:#1C1F3B;margin-bottom:10px}}
.scr svg{{display:block;filter:drop-shadow(0 8px 18px rgba(0,0,0,.08))}}
ol{{list-style:none;margin-top:14px;display:flex;flex-direction:column;gap:7px}}
li{{font-size:12.5px;line-height:1.4;color:#3A3A3A;display:flex;gap:8px}}
li span{{flex:none;width:18px;height:18px;border-radius:50%;background:#D2492A;color:#fff;font-size:10.5px;font-weight:700;display:grid;place-items:center;margin-top:1px}}
.foot{{margin-top:34px;display:flex;justify-content:space-between;font-size:13px;color:#8C8B9F}}
</style></head><body><section class="board" id="wf">
<div class="kicker">Stage 2 · Low-fidelity wireframes</div>
<h1>Ten screens, <em>sketched before styling</em></h1>
<p class="lede">Greyscale on purpose: this stage is about layout, hierarchy and flow, not colour. Red notes explain why each screen works the way it does, with links back to the Stage 1 research.</p>
<div class="grid">{cards}</div>
<div class="foot"><span>Built in Figma (page "Stage 2 · Low-fi wireframes") · exported for the README</span><span>MindPatch · Stage 2</span></div>
</section></body></html>'''
open('source/stage2/wireframes.html','w').write(page)
