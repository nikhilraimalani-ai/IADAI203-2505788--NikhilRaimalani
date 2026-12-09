import json
def patch(mood=4, size=120, level=2, gear=None):
    o = json.dumps({"mood": mood, "size": size, "level": level, "gear": gear or []})
    return f"<span class='pp' data-o='{o}'></span>"
def page(stage, stagename, title, lede, body, label):
    return f"""<!doctype html><html lang="en-GB"><head><meta charset="utf-8"><link rel="stylesheet" href="../shared/theme.css"><link rel="stylesheet" href="board.css"><script src="../shared/patch.js"></script></head>
<body><div class="board"><div class="head"><div><span class="stage">{stage} <i>{stagename}</i></span><h1>{title}</h1><p class="lede">{lede}</p></div></div>
{body}
<div class="foot"><span>MindPatch · Nikhil Raimalani · Critical and Creative Thinking</span><span>{stage} · {label}</span></div></div>
<script>document.querySelectorAll('.pp').forEach(e=>{{e.outerHTML=patchSVG(JSON.parse(e.dataset.o))}})</script></body></html>"""
