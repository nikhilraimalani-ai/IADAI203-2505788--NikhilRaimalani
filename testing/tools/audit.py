"""
Automated accessibility audit of the prototype screens.
- Colour contrast: axe-core 4.10 (WCAG 2.2 AA: 4.5:1 normal text, 3:1 large text)
- Tap targets: every tappable area measured against 44 x 44 pt (Apple HIG; WCAG 2.5.5 AAA) and 24 x 24 (WCAG 2.5.8 AA)
- Text size: any visible text under 12 px
Usage: python audit.py <screens.html> <out.json>
"""
import asyncio, json, sys
from playwright.async_api import async_playwright

import os
AXE = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "node_modules/axe-core/axe.min.js")).read()   # npm install (see package.json)

JS = r"""async (sid) => {
  const scr = document.getElementById(sid);
  const R = scr.getBoundingClientRect();
  const res = await axe.run(scr, { runOnly: { type: 'rule', values: ['color-contrast'] } });
  const contrast = res.violations.flatMap(v => v.nodes.map(n => ({
    text: (n.target && document.querySelector(n.target[0]) ? (document.querySelector(n.target[0]).innerText ?? document.querySelector(n.target[0]).textContent ?? '') : '').trim().slice(0, 60),
    ratio: n.any[0].data.contrastRatio, need: n.any[0].data.expectedContrastRatio,
    fg: n.any[0].data.fgColor, bg: n.any[0].data.bgColor, size: n.any[0].data.fontSize })));
  const incomplete = res.incomplete.flatMap(v => v.nodes.map(n => n.target[0]));
  const targets = [...scr.querySelectorAll('[data-go], .btn, .chip, [role=button]'), ...[...scr.querySelectorAll('#toggles > div')]].map(el => {
    const r = el.getBoundingClientRect();
    let label = ((el.innerText ?? el.textContent) || '').trim().split('\n')[0] || el.getAttribute('aria-label') || (el.classList.contains('back') ? 'back/close icon' : 'icon');
    return { label: label.slice(0, 40), w: Math.round(r.width), h: Math.round(r.height), go: el.dataset.go || null };
  }).filter(t => t.w > 0);
  const small = [];
  const walker = document.createTreeWalker(scr, NodeFilter.SHOW_TEXT);
  let node;
  while ((node = walker.nextNode())) {
    const t = node.textContent.trim(); if (!t) continue;
    const el = node.parentElement, cs = getComputedStyle(el);
    if (cs.visibility === 'hidden' || cs.display === 'none' || +cs.opacity === 0) continue;
    const fs = parseFloat(cs.fontSize);
    if (fs < 12) small.push({ text: t.slice(0, 40), px: fs });
  }
  return { id: sid, title: scr.dataset.title, contrast, incomplete, targets, small };
}"""


def lum(c):
    c = [x / 255 for x in c]
    c = [x / 12.92 if x <= 0.03928 else ((x + 0.055) / 1.055) ** 2.4 for x in c]
    return 0.2126 * c[0] + 0.7152 * c[1] + 0.0722 * c[2]


def worst_ratio(css, png):
    """Contrast of the text colour against the background pixels behind it (10th-percentile worst case)."""
    import io, re
    from PIL import Image
    v = [float(x) for x in re.findall(r"[\d.]+", css)]
    r, g, b_, a = (v + [1.0])[:4]
    im = Image.open(io.BytesIO(png)).convert("RGB")
    px = list(im.get_flattened_data()) if hasattr(im, "get_flattened_data") else list(im.getdata())
    ratios = []
    for p in px[:: max(1, len(px) // 400)]:
        fg = [r * a + p[0] * (1 - a), g * a + p[1] * (1 - a), b_ * a + p[2] * (1 - a)]
        l1, l2 = lum(fg), lum(p)
        ratios.append((max(l1, l2) + 0.05) / (min(l1, l2) + 0.05))
    ratios.sort()
    return ratios[len(ratios) // 10]


async def main(path, out):
    async with async_playwright() as p:
        b = await p.chromium.launch()
        pg = await b.new_page(viewport={"width": 2240, "height": 1000})
        await pg.goto("file://" + os.path.abspath(path))
        await pg.wait_for_timeout(600)
        await pg.add_script_tag(content=AXE)
        ids = await pg.evaluate("[...document.querySelectorAll('.screen')].map(s => s.id)")
        res = [await pg.evaluate(JS, i) for i in ids]
        # pixel-based contrast for text axe could not judge (gradients, images, overlaps)
        for r in res:
            out_inc = []
            for sel in r["incomplete"]:
                el = await pg.query_selector(sel)
                if not el:
                    continue
                info = await el.evaluate("""e => { const cs = getComputedStyle(e); return { text: (e.innerText || e.textContent || '').trim().slice(0, 50),
                    color: cs.color, size: parseFloat(cs.fontSize), weight: +cs.fontWeight } }""")
                box = await el.bounding_box()
                if not box or box["width"] < 1:
                    continue
                await el.evaluate("e => { e.dataset.c = e.style.color; e.style.color = 'transparent'; e.style.textShadow = 'none';"
                                  " e.querySelectorAll('*').forEach(k => k.style.color = 'transparent'); }")
                png = await pg.screenshot(clip=box, full_page=True)
                await el.evaluate("e => { e.style.color = e.dataset.c; e.querySelectorAll('*').forEach(k => k.style.color = ''); }")
                ratio = worst_ratio(info["color"], png)
                large = info["size"] >= 24 or (info["size"] >= 18.66 and info["weight"] >= 700)
                out_inc.append(dict(info, ratio=round(ratio, 2), need=3.0 if large else 4.5, ok=ratio >= (3.0 if large else 4.5)))
            r["pixel_contrast"] = out_inc
        await b.close()
    json.dump(res, open(out, "w"), ensure_ascii=False, indent=1)
    nc = sum(len(r["contrast"]) for r in res)
    t44 = [(r["id"], t) for r in res for t in r["targets"] if min(t["w"], t["h"]) < 44]
    t24 = [(r["id"], t) for r in res for t in r["targets"] if min(t["w"], t["h"]) < 24]
    ns = sum(len(r["small"]) for r in res)
    nt = sum(len(r["targets"]) for r in res)
    pf = [(r["id"], x) for r in res for x in r.get("pixel_contrast", []) if not x["ok"]]
    print(f"screens {len(res)} | contrast failures {nc} + {len(pf)} on gradients/images (of {sum(len(r.get('pixel_contrast', [])) for r in res)} measured) | "
          f"targets {nt}: under 44pt {len(t44)}, under 24 {len(t24)} | text under 12px {ns}")
    return res

if __name__ == "__main__":
    asyncio.run(main(sys.argv[1], sys.argv[2]))
