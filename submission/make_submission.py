"""Builds submission/MindPatch-Submission.pdf from submission/details.json. Run from the repo root: python3 submission/make_submission.py"""
import json, os, asyncio
from html import escape as e
from playwright.async_api import async_playwright
HERE = os.path.dirname(os.path.abspath(__file__))
d = json.load(open(os.path.join(HERE, "details.json"), encoding="utf-8"))
rows = [("Student name", d["name"]), ("Registration number", d["registration_number"]), ("Student ID", d["student_id"]),
        ("CRS", d["crs"]), ("Course", d["course"]), ("School", d["school"]), ("Assessment", d["assessment"]), ("Submitted", d["date"])]
links = [("GitHub repository", d["github_url"]), ("Clickable prototype (Canva)", d["canva_url"]), ("Low-fi wireframes (Figma)", d["figma_url"]),
         ("AI planner simulator", d["simulator_url"])]
html = f"""<!doctype html><html><head><meta charset="utf-8">
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;600;700&family=Lora:ital,wght@0,600;1,500&display=swap" rel="stylesheet">
<style>@page{{size:A4;margin:22mm 20mm}}body{{font-family:'DM Sans',sans-serif;color:#1C1F3B;font-size:11.5pt;line-height:1.45}}
h1{{font-family:Lora,serif;font-size:26pt;margin:0 0 2mm}}h1 i{{color:#4547B8;font-weight:500}}.k{{font-size:9pt;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#4547B8}}
table{{width:100%;border-collapse:collapse;margin:6mm 0}}td{{padding:2.6mm 0;border-bottom:1px solid #ECE6DA;vertical-align:top}}td:first-child{{width:64mm;color:#585C78;font-weight:600}}
a{{color:#4547B8;word-break:break-all}}h2{{font-family:Lora,serif;font-size:15pt;margin:8mm 0 2mm}}.note{{font-size:9.5pt;color:#585C78;margin-top:8mm}}</style></head><body>
<div class="k">Year 2 Summative · Critical and Creative Thinking</div><h1>MindPatch: <i>digital detox and wellness planner</i></h1>
<table>{''.join(f'<tr><td>{e(a)}</td><td>{e(b)}</td></tr>' for a, b in rows)}</table>
<h2>Links</h2><table>{''.join(f'<tr><td>{e(a)}</td><td><a href="{e(b)}">{e(b)}</a></td></tr>' for a, b in links)}</table>
<h2>What's in the repository</h2><p>Research and personas (Stage 1), ideation and wireframes (Stage 2), the clickable hi-fi prototype (Stage 3), the AI logic with code, tests and a simulator (Stage 4), and two rounds of testing with two iterations (Stage 5). Start with README.md.</p>
<p class="note">Repository access has been given to {e(d["collaborator"])}.</p></body></html>"""
open(os.path.join(HERE, "submission.html"), "w", encoding="utf-8").write(html)
async def main():
    async with async_playwright() as p:
        b = await p.chromium.launch(); pg = await b.new_page()
        await pg.goto("file://" + os.path.join(HERE, "submission.html")); await pg.wait_for_timeout(800)
        await pg.pdf(path=os.path.join(HERE, "MindPatch-Submission.pdf"), format="A4", print_background=True)
        await b.close()
asyncio.run(main())
print("wrote submission/MindPatch-Submission.pdf")
