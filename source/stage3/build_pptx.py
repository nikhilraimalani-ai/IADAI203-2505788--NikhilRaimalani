"""Build an editable, linked PPTX (for Canva import) from extract.json."""
import json, copy
from pptx import Presentation
from pptx.util import Emu, Pt
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.oxml.ns import qn
from lxml import etree

PX = 9525
D = json.load(open('extract.json'))
prs = Presentation()
prs.slide_width, prs.slide_height = Emu(393 * PX), Emu(852 * PX)
layout = prs.slide_layouts[6]
A = 'http://schemas.openxmlformats.org/drawingml/2006/main'

def E(v): return Emu(int(round(v * PX)))
def rgb(c): return RGBColor(int(c['r']), int(c['g']), int(c['b']))

def set_alpha(fill_elm_color, a):
    if a >= 0.999: return
    al = etree.SubElement(fill_elm_color, qn('a:alpha')); al.set('val', str(int(a * 100000)))

def solid(shape_fill, c, o=1.0):
    shape_fill.solid(); shape_fill.fore_color.rgb = rgb(c)
    clr = shape_fill._xPr.find('.//' + qn('a:srgbClr'))
    set_alpha(clr, c['a'] * o)

def gradient(fill, g, o=1.0):
    fill.gradient()
    fill.gradient_angle = (90 - g['ang']) % 360
    gs_lst = fill._xPr.find('.//' + qn('a:gsLst'))
    for gs in list(gs_lst): gs_lst.remove(gs)
    for s in g['stops']:
        gs = etree.SubElement(gs_lst, qn('a:gs')); gs.set('pos', str(int(s['p'] * 1000)))
        clr = etree.SubElement(gs, qn('a:srgbClr')); clr.set('val', '%02X%02X%02X' % (int(s['c']['r']), int(s['c']['g']), int(s['c']['b'])))
        set_alpha(clr, s['c']['a'] * o)

def shadow(shape):
    spPr = shape._element.spPr
    eff = etree.SubElement(spPr, qn('a:effectLst'))
    sh = etree.SubElement(eff, qn('a:outerShdw'))
    sh.set('blurRad', str(24 * PX)); sh.set('dist', str(6 * PX)); sh.set('dir', '5400000'); sh.set('algn', 't'); sh.set('rotWithShape', '0')
    c = etree.SubElement(sh, qn('a:srgbClr')); c.set('val', '1C1F3B')
    a = etree.SubElement(c, qn('a:alpha')); a.set('val', '9000')

def no_line(shape): shape.line.fill.background()

def clean_style(shape):
    st = shape._element.find(qn('p:style'))
    if st is not None: shape._element.remove(st)
    spPr = shape._element.spPr
    if spPr.find(qn('a:effectLst')) is None: etree.SubElement(spPr, qn('a:effectLst'))

slides = {}
for d in D:
    s = prs.slides.add_slide(layout)
    slides[d['id']] = s
    bgf = s.background.fill
    if d['grad']: gradient(bgf, d['grad'])
    elif d['bg']: solid(bgf, d['bg'])

stats = {}
for d in D:
    s = slides[d['id']]; n = 0
    for it in d['items']:
        t = it['t']
        if t == 'box':
            w, h = it['w'], it['h']; r = it['rad']; m = min(w, h)
            if r[0] >= m / 2 - 0.5 and r[2] >= m / 2 - 0.5 and abs(w - h) < 0.6: st = MSO_SHAPE.OVAL
            elif max(r) < 0.5: st = MSO_SHAPE.RECTANGLE
            elif r[0] > 0 and r[2] < 0.5: st = MSO_SHAPE.ROUND_2_SAME_RECTANGLE
            else: st = MSO_SHAPE.ROUNDED_RECTANGLE
            sh = s.shapes.add_shape(st, E(it['x']), E(it['y']), E(w), E(h))
            st_el = sh._element.find(qn('p:style'))
            if st_el is not None: sh._element.remove(st_el)
            if st in (MSO_SHAPE.ROUNDED_RECTANGLE, MSO_SHAPE.ROUND_2_SAME_RECTANGLE):
                sh.adjustments[0] = min(0.5, r[0] / m)
            if it['grad']: gradient(sh.fill, it['grad'], it['o'])
            elif it['bg'] and it['bg']['a'] > 0: solid(sh.fill, it['bg'], it['o'])
            else: sh.fill.background()
            if it['border']:
                sh.line.color.rgb = rgb(it['border']['c']); sh.line.width = E(it['border']['w'])
                if it['border']['dash']: sh.line.dash_style = 7  # dash
            else: no_line(sh)
            if it['shadow'] and ('24px' in it['shadow'] or '30px' in it['shadow'] or '32px' in it['shadow']): shadow(sh)
            elif sh._element.spPr.find(qn('a:effectLst')) is None: etree.SubElement(sh._element.spPr, qn('a:effectLst'))
            sh.text_frame.text = ''
            sh.name = 'Shape'
        elif t == 'hline':
            sh = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, E(it['x']), E(it['y'] + it['h'] / 2), E(it['x'] + it['w']), E(it['y'] + it['h'] / 2))
            clean_style(sh); sh.line.color.rgb = rgb(it['c']); sh.line.width = E(it['h'])
            if it['dash']: sh.line.dash_style = 7
            sh.name = 'Divider'
        elif t == 'svg':
            pic = s.shapes.add_picture(f"svg/{it['id']}.png", E(it['x']), E(it['y']), E(it['w']), E(it['h']))
            pic.name = 'Icon'
            if it['o'] < 0.999:
                blip = pic._element.find('.//' + qn('a:blip'))
                am = etree.SubElement(blip, qn('a:alphaModFix')); am.set('amt', str(int(it['o'] * 100000)))
        elif t == 'text':
            pad = 6
            x, w = it['x'], it['w'] + pad
            if it['align'] == 'center': x -= pad / 2
            elif it['align'] in ('right', 'end'): x -= pad
            tb = s.shapes.add_textbox(E(x), E(it['y']), E(w), E(max(it['h'], 8)))
            tf = tb.text_frame
            tf.margin_left = tf.margin_right = tf.margin_top = tf.margin_bottom = 0
            tf.word_wrap = it['lines'] > 1
            tf.auto_size = None
            tf.vertical_anchor = MSO_ANCHOR.TOP
            # split runs into paragraphs on \n
            paras = [[]]
            for rn in it['runs']:
                parts = rn['txt'].split('\n')
                for k, ptxt in enumerate(parts):
                    if k: paras.append([])
                    if ptxt: paras[-1].append(dict(rn, txt=ptxt))
            for pi, pr in enumerate(paras):
                para = tf.paragraphs[0] if pi == 0 else tf.add_paragraph()
                para.alignment = {'center': PP_ALIGN.CENTER, 'right': PP_ALIGN.RIGHT, 'end': PP_ALIGN.RIGHT}.get(it['align'], PP_ALIGN.LEFT)
                para.line_spacing = Pt(it['lh'] * 0.75)
                for rn in pr:
                    run = para.add_run(); run.text = rn['txt'].upper() if rn['up'] else rn['txt']
                    f = run.font; f.size = Pt(rn['size'] * 0.75); f.bold = rn['w'] >= 600; f.italic = rn['it']
                    f.name = 'Lora' if rn['fam'].lower().startswith('lora') else 'DM Sans'
                    f.color.rgb = rgb(rn['c'])
                    rPr = run._r.get_or_add_rPr()
                    if rn['ls']: rPr.set('spc', str(int(rn['ls'] * 75)))
                    a = rn['c']['a'] * it['o']
                    if a < 0.999:
                        clr = rPr.find('.//' + qn('a:srgbClr')); set_alpha(clr, a)
            tb.name = 'Text: ' + ''.join(r['txt'] for r in it['runs'])[:40]
        n += 1
    # hotspots on top
    for ln in d['links']:
        hs = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, E(ln['x']), E(ln['y']), E(ln['w']), E(ln['h']))
        hs.fill.solid(); hs.fill.fore_color.rgb = RGBColor(255, 255, 255)
        set_alpha(hs.fill._xPr.find('.//' + qn('a:srgbClr')), 0.01)
        no_line(hs); clean_style(hs); hs.text_frame.text = ''
        hs.name = f"Link → {ln['go']}"
        hs.click_action.target_slide = slides[ln['go']]
    # speaker notes
    titles = {x['id']: x['title'] for x in D}
    notes = s.notes_slide.notes_text_frame
    notes.text = d['title'] + '\nLinks on this screen: ' + ', '.join(sorted(set(titles[l['go']] for l in d['links'])))
    stats[d['id']] = n

prs.save('../../prototype/MindPatch-Stage3-Prototype.pptx')
print(stats)
