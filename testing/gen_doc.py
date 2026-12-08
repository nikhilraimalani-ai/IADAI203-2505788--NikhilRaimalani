"""Fills doc_template.md with tables from results/findings.json -> docs/05-testing-and-iteration.md"""
import json, os
D = json.load(open("results/findings.json")); A = D["audit"]
t = open("doc_template.md", encoding="utf-8").read()
aud = "| | v1.0 (round 1) | v1.1 (round 2) | v1.2 (final check) |\n|---|---|---|---|\n"
aud += "| Text below WCAG AA contrast | " + " | ".join(str(A[v]["contrast_fail"]) for v in ("1.0", "1.1", "1.2")) + " |\n"
aud += "| Tap targets under 44 × 44 pt | " + " | ".join(f'{A[v]["targets_under_44"]} of {A[v]["targets"]}' for v in ("1.0", "1.1", "1.2")) + " |\n"
aud += "| Tap targets under 24 × 24 px (WCAG AA) | " + " | ".join(str(A[v]["targets_under_24"]) for v in ("1.0", "1.1", "1.2")) + " |\n"
aud += "| Text under 11 px | " + " | ".join(str(A[v]["text_under_11"]) for v in ("1.0", "1.1", "1.2")) + " |"
ft = "| ID | Screen | Heuristic | Severity | What was wrong | What changed | Fixed in |\n|---|---|---|---|---|---|---|\n"
ft += "\n".join(f"| {f[0]} | {f[1]} | {f[2]} | {f[3]} | {f[4]} | {f[5]} | {f[6]} |" for f in D["findings"])
wt = "| | Persona | Task | v1.0 | v1.1 | v1.2 | Notes |\n|---|---|---|---|---|---|---|\n"
wt += "\n".join(f"| {w[0]} | {w[1]} | {w[2]} | " + " | ".join("completes" if r == "pass" else "**blocked**" for r in w[3]) + f" | {w[4]} |" for w in D["walkthroughs"])
t = t.replace("{{AUDIT_TABLE}}", aud).replace("{{FINDINGS_TABLE}}", ft).replace("{{WALK_TABLE}}", wt)
t = t.replace("{{A10C}}", str(A["1.0"]["contrast_fail"])).replace("{{A10T}}", str(A["1.0"]["targets_under_44"]))
assert "{{" not in t
open("../docs/05-testing-and-iteration.md", "w", encoding="utf-8").write(t)
print("ok", len(t))
