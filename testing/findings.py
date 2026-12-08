"""All Stage 5 findings in one place. The doc tables and the boards are generated from this file."""
import json, os

HEUR = {"H1": "Visibility of system status", "H2": "Match with the real world", "H3": "User control and freedom",
        "H4": "Consistency and standards", "H5": "Error prevention", "H6": "Recognition rather than recall",
        "H7": "Flexibility and efficiency", "H8": "Aesthetic and minimalist design",
        "H9": "Recognise and recover from errors", "H10": "Help and documentation"}
SEV = {0: "not a problem", 1: "cosmetic", 2: "minor", 3: "major", 4: "catastrophe"}

# id, screens, heuristic(s), severity (Nielsen 0-4), what was wrong, fix, fixed in
FINDINGS = [
    ("F1", "02", "H1, H4", 3, "Home showed tonight's plan and a 4 pm mood before the evening check-in, while its own card said “Log your mood and I'll plan tonight's breaks”. It also contradicted the Stage 4 logic, which only plans after the check-in.", "Home now shows the after-check-in state: checked in at 9:41 pm, mood from that check-in, and all three plan items.", "v1.1"),
    ("F2", "08, 09", "H1", 3, "There was no way to say which break ideas you actually did, but the Stage 4 learning (L1) depends on exactly that.", "The reward sheet asks “What did you do? It helps me pick better ideas”, with one tick per idea.", "v1.1"),
    ("F3", "10, 11", "H6 + WCAG 1.4.1", 3, "Mood was shown by colour alone in the journal (5 coloured circles) and in the month calendar, with no labels or legend.", "Each journal circle has a face. The calendar has a 1 to 5 legend.", "v1.1"),
    ("F4", "14", "H3", 3, "Nowhere to set a deadline, a social budget or a cut-off, although the plan uses all three (“IA due Friday”, rule R11). Rohan couldn't set his cut-off at all.", "Me has a “Your week” list: study blocks, sleep goal, quiet hours, deadlines, social budget, cut-off.", "v1.1"),
    ("F5", "12", "H3 + ethics", 3, "“Phone outside the bedroom” appeared in Aanya's habits without her agreeing to it.", "It's now a suggestion with the reason (“Late nights: 3 of the last 5”) and Add / Not now.", "v1.1"),
    ("F6", "14", "H1, H3", 2, "No way to see or reset what MindPatch has learned about you.", "Added “What MindPatch has learned · Reset” to Me.", "v1.1"),
    ("F7", "07", "H1, H5", 2, "The pause card's countdown (“3”) wasn't explained, and the first option was highlighted, so it looked pre-selected.", "Labelled “3-sec pause”. All three options now look the same.", "v1.2"),
    ("F8", "06", "H4", 2, "The quiet-hours line said “no nudges … in study blocks”, but the pause card does appear in focus blocks.", "Now says “No notifications”, which is what the guardrail (G1) actually covers.", "v1.2"),
    ("F9", "12", "H2", 2, "The weekly insight sounded like a proven effect and didn't say how little data it rests on.", "Added “4 days vs 6 days · a pattern, not proof”.", "v1.2"),
    ("F10", "13", "H4", 2, "“Close MindPatch”: iPhone apps shouldn't close themselves (Apple Human Interface Guidelines).", "Renamed “Done for tonight”.", "v1.2"),
    ("F11", "04", "H1, H10", 2, "The note box didn't say whether the AI reads your note (it doesn't).", "“Only you see notes. The plan uses your mood and tags, never this text.”", "v1.2"),
    ("F12", "06", "H7", 2, "The AI produces a group-chat digest suggestion (R9), but it appeared on no screen, so Meher could never turn it on.", "Shown on the plan screen as a suggestion for tomorrow, with Not now / Turn on.", "v1.2"),
    ("F13", "06 → 07", "H2", 1, "Tapping Start on the focus block jumped straight to the pause card, with no hint of why.", "The pause card now says “You opened Instagram during your focus block”.", "v1.2"),
    ("F14", "12", "H6", 1, "The garden's 14 dots had no legend for done, rest and today.", "Caption: “Blue is today. Dashed is a rest day”.", "v1.2"),
    ("F15", "08", "H1", 1, "The break screen said “Breathe in…” before the break had started.", "Now says “Ready when you are” until you tap Start.", "v1.2"),
    ("F16", "03", "H8", 1, "Two ways to choose a mood (slider and faces) are shown apart.", "Not changed: they update each other, the faces are the quick path and the slider is for fine-tuning. To check with real users.", "won't fix"),
    ("F17", "06", "H1", 1, "After “Not now” there's no message saying whether the app will ask again.", "Not changed in the prototype (it would need a new state). Noted for the real build: a short “Okay, not tonight” toast.", "noted"),
    # found in round 2 (caused or missed by iteration 1)
    ("N1", "03", "WCAG 1.4.3", 2, "Round-2 audit: iteration 1's fix for the grey mood-scale labels had silently matched nothing on screen 03. My change log said it was done.", "Fixed properly. Iteration 2's script stops if any change doesn't match exactly once.", "v1.2"),
    ("N2", "14", "H2", 2, "Iteration 1 shortened the helpline button to just “14416”, which loses the verb, so it isn't obvious it calls.", "Back to “Call 14416”.", "v1.2"),
    ("N3", "03", "H1", 1, "The disabled Next button gave no reason and was hard to read (2.2:1).", "Now says “Pick a face to continue”, readable at 5.2:1.", "v1.2"),
    ("N4", "14", "H1", 1, "“What MindPatch has learned” leads to a screen that isn't in the prototype.", "Prototype limit. The web simulator from Stage 4 shows exactly this view.", "noted"),
]

# cognitive walkthroughs (Wharton et al., 1994): task, persona, result per round, note
WALKS = [
    ("W1", "Aanya", "Answer the 9:41 pm check-in and get tonight's plan", ["pass", "pass", "pass"], "Five taps from the lock screen. “Step 1 of 2” and “Step 2 of 2” show progress."),
    ("W2", "Aanya", "Take the break and tell the app which ideas she did", ["fail", "pass", "pass"], "Round 1: no control existed (F2). Round 2: “What did you do?” on the reward sheet."),
    ("W3", "Aanya", "Change the IA deadline the plan is using", ["fail", "pass", "pass"], "Round 1: the plan mentions the IA, but no screen lets you change it (F4)."),
    ("W4", "Rohan", "Set a 1 am cut-off for gaming nights", ["fail", "pass", "pass"], "Round 1: no cut-off setting anywhere (F4), so rule R11 could never start."),
    ("W5", "Rohan", "Skip tonight's break without being nagged", ["pass", "pass", "pass"], "“Not now” works. No message says whether it will ask again (F17, noted)."),
    ("W6", "Meher", "Check that her parents can't see her journal or screen time", ["pass", "pass", "pass"], "“Share a weekly summary: Off”, “Private” on journal entries. Re-checked after iteration 1 moved rows on the Me screen."),
    ("W7", "Meher", "Stop group chats buzzing during homework", ["fail", "fail", "pass"], "The AI made the digest suggestion (R9) but no screen showed it (F12). Fixed in iteration 2."),
]

AUDIT = {}
for v in ("1.0", "1.1", "1.2"):
    r = json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), f"results/audit-v{v}.json")))
    axe = sum(len(s["contrast"]) for s in r)
    # pixel-measured items: exclude 3 confirmed false positives (ring inside the box) and text dimmed behind a modal sheet
    fp = {("s05", "6h 20m"), ("s05", "goal 5h"), ("s07", "3"), ("s10", "Journal")}
    pix = sum(1 for s in r for x in s.get("pixel_contrast", []) if not x["ok"] and (s["id"], x["text"].split("\n")[0]) not in fp)
    disabled = sum(1 for s in r for c in s["contrast"] if c["text"] == "Next: screen time")
    tg = [t for s in r for t in s["targets"]]
    AUDIT[v] = {"contrast_fail": axe + pix, "contrast_fail_excl_disabled": axe + pix - disabled,
                "targets": len(tg), "targets_under_44": sum(min(t["w"], t["h"]) < 44 for t in tg),
                "targets_under_24": sum(min(t["w"], t["h"]) < 24 for t in tg),
                "text_under_11": sum(1 for s in r for x in s["small"] if x["px"] < 11)}

if __name__ == "__main__":
    json.dump({"findings": FINDINGS, "walkthroughs": WALKS, "audit": AUDIT}, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "results/findings.json"), "w"), ensure_ascii=False, indent=1)
    print(json.dumps(AUDIT, indent=1))
    from collections import Counter
    print(Counter((f[6], f[3]) for f in FINDINGS))
