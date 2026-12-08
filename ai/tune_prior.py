"""Tries different strengths for the starting guess (prior) and reports the trade-off. SIMULATED data."""
import json, simulate as S, mindpatch_ai as ai
out = {}
for k in (1, 2, 4, 8, 16):
    ai.LIM["prior_strength"] = k
    out[k] = {}
    for key in ("aanya", "rohan", "meher"):
        off = [S.run_metrics(S.run(key, False, seed=s, days=42), 0, 42) for s in range(1, 201)]
        on = [S.run_metrics(S.run(key, True, seed=s, days=42), 0, 42) for s in range(1, 201)]
        out[k][key] = round(S.pooled(on, "break_ideas_done_rate") - S.pooled(off, "break_ideas_done_rate"), 3)
    print(k, out[k])
json.dump(out, open("results/prior_tuning.json", "w"), indent=1)
