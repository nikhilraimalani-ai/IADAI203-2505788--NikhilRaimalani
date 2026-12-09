# Boards

Each stage board is written in Python (`s1.py` to `s5.py`) as HTML and rendered to PNG with Playwright:

```
cd boards && python3 build.py          # all boards
python3 build.py s4                    # one stage
```

The images end up in `assets/boards/`. Boards that show app screens read them from `boards/img/` (copy them from `assets/screens/` first). The mascot on the boards is drawn by `shared/patch.js`, the same code as in the app.
