# How the images and prototype files were made

Everything in `assets/` and `prototype/` was drawn by these scripts. Install `requirements.txt` first, then run `playwright install chromium`.

| Stage | Run from | Commands | Makes |
|---|---|---|---|
| 1 | repo root | `python3 source/stage1/shot.py` | `assets/stage1/*.png` from `boards.html` |
| 2 | repo root | `python3 source/stage2/wf_spec.py` → `python3 source/stage2/wf_render.py` → `python3 source/stage2/shot2.py` | wireframes and `assets/stage2/*.png` |
| 3 | `source/stage3` | `./rebuild_all.sh` | the 15 screens as PNGs, the PowerPoint file for Canva, the clickable PDF, the breathing animation and the contact sheet, all from `screens.html` |
| 4 | `source/stage4` | `python3 charts.py` → `python3 flow.py` → `python3 build_boards.py` | charts, flowcharts and `assets/stage4/*.png`, from the results in `ai/` |
| 5 | `testing` | `python3 findings.py` → `python3 build_boards5.py` → `python3 gen_doc.py` | `assets/stage5/*.png` and `docs/05-testing-and-iteration.md`, from the audit results |

`source/stage3/screens.html` is the current prototype (v1.2). The earlier versions are in `testing/screens-v1.0.html` and `screens-v1.1.html`, and `testing/iter1.py` and `iter2.py` turn one into the next.
