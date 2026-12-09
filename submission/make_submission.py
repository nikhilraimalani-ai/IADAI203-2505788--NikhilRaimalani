"""Builds submission/IADAI203-2505788-NikhilRaimalani.pdf from details.json. Run from the repo root."""
import json, os, asyncio
from html import escape as e
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
d = json.load(open(os.path.join(HERE, "details.json"), encoding="utf-8"))
rows = [("Student name", d["name"]), ("Registration number", d["registration_number"]), ("Student ID", d["student_id"]), ("CRS", d["crs"]), ("Course", d["course"]), ("School", d["school"]), ("Assessment", d["assessment"])]
links = [("GitHub repository", d["github_url"]), ("Working prototype", d["prototype_url"]), ("Canva clickable prototype", d["canva_url"]), ("Figma (screens and boards)", d["figma_url"])]
html = f"""<!doctype html><html><head><meta charset="utf-8"><link rel="stylesheet" href="file://{ROOT}/shared/theme.css"><script src="file://{ROOT}/shared/patch.js"></script>
<style>@page{{size:A4;margin:0}}body{{margin:0;font-family:Nunito;color:#2A2342}}.p{{width:210mm;height:296mm;overflow:hidden;padding:16mm 18mm;box-sizing:border-box;background:radial-gradient(500px 300px at 0 0,#FFE6D6,transparent 70%),radial-gradient(500px 300px at 100% 100%,#E9E2FF,transparent 70%),#FFF8EE}}
h1{{font-family:Fredoka;font-weight:700;font-size:34pt;margin:3mm 0 0;line-height:1}}h1 i{{font-style:normal;color:#6C4CF1}}.k{{font-weight:800;font-size:9pt;letter-spacing:.12em;text-transform:uppercase;color:#655E80}}
.lead{{font-size:12pt;font-weight:600;color:#5B5475;margin-top:3mm}}.c{{background:#fff;border-radius:14px;padding:4mm 6mm;margin-top:4mm;border:1.5px solid #F1E8DA}}
table{{width:100%;border-collapse:collapse;font-size:11.5pt}}td{{padding:2mm 0;border-bottom:1px solid #F1E8DA;vertical-align:top}}tr:last-child td{{border-bottom:0}}td:first-child{{width:55mm;color:#655E80;font-weight:700}}td:last-child{{font-weight:700}}
a{{color:#5136C9;word-break:break-all}}h2{{font-family:Fredoka;font-weight:600;font-size:16pt;margin:0 0 2mm}}.note{{font-size:10pt;color:#5B5475;font-weight:600;margin-top:5mm}}</style></head><body><div class="p">
<div style="display:flex;justify-content:space-between;align-items:flex-start"><div><div class="k">Year 2 Summative · Critical and Creative Thinking</div><h1>MindPatch<br><i>wellness planner</i></h1><p class="lead">A playful digital detox and wellness planner for students, with an AI planner that learns after 5 days.</p></div><div id="pt"></div></div>
<div class="c"><table>{''.join(f'<tr><td>{e(a)}</td><td>{e(b)}</td></tr>' for a, b in rows)}</table></div>
<div class="c"><h2>Links</h2><table>{''.join(f'<tr><td>{e(a)}</td><td><a href="{e(b)}">{e(b)}</a></td></tr>' for a, b in links)}</table></div>
<div class="c"><h2>What's in the repository</h2><p style="font-size:10.5pt;line-height:1.45;margin:0">Stage 1 research, personas, journey map, app review, behaviour science and mood board · Stage 2 SCAMPER, user flow and wireframes · Stage 3 the working prototype with all five features · Stage 4 AI flowchart, pseudocode, rules and a 21-day simulated behaviour log · Stage 5 testing, two iterations with before and after screens, and ethics. Start with README.md.</p></div>
<p class="note">Repository access has been given to {e(d["collaborator"])}.</p></div>
<script>document.getElementById('pt').innerHTML=patchSVG({{mood:5,size:100,level:3}})</script></body></html>"""
open(os.path.join(HERE, "submission.html"), "w", encoding="utf-8").write(html)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        await pg.goto("file://" + os.path.join(HERE, "submission.html")); await pg.evaluate("document.fonts.ready"); await pg.wait_for_timeout(500)
        await pg.pdf(path=os.path.join(HERE, "IADAI203-2505788-NikhilRaimalani.pdf"), format="A4", print_background=True)
        await b.close()
asyncio.run(main()); os.remove(os.path.join(HERE, "submission.html"))
print("wrote submission/IADAI203-2505788-NikhilRaimalani.pdf")
