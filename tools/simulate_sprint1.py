"""Simulated Sprint 1 (2026-12-07 → 2026-12-18, 10 working days): daily remaining SWP and burndown chart.

Completion day of each Done issue is a simulation input (the team's daily progress), recorded here so the chart
and progress-report.md are reproducible. Output: progress/burndown-sprint1.png and progress/sprint1-daily.json
"""
import json
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

HERE = os.path.dirname(__file__)
OUT = os.path.join(HERE, "..", "progress")
SWP = json.load(open(os.path.join(HERE, "swp-final.json"), encoding="utf-8"))
DAYS = ["12/07", "12/08", "12/09", "12/10", "12/11", "12/14", "12/15", "12/16", "12/17", "12/18"]
# working-day index (1..10) → issue numbers that reached Done at the end of that day
DONE_ON = {2: [13, 9], 3: [49, 50, 65], 4: [3], 5: [7, 47], 6: [4, 60], 7: [5], 8: [23, 51], 9: [6, 48], 10: [8, 20]}
COMMITTED = [3, 4, 5, 6, 7, 8, 9, 13, 17, 20, 21, 22, 23, 24, 47, 48, 49, 50, 51, 58, 60, 65]

total = sum(SWP[str(n)] for n in COMMITTED)
remaining, rows = total, [{"day": "start", "remaining": total, "ideal": total}]
for i, day in enumerate(DAYS, start=1):
    remaining -= sum(SWP[str(n)] for n in DONE_ON.get(i, []))
    rows.append({"day": day, "remaining": remaining, "ideal": round(total - total * i / len(DAYS), 1),
                 "done": DONE_ON.get(i, [])})

os.makedirs(OUT, exist_ok=True)
json.dump({"committedSWP": total, "rows": rows}, open(os.path.join(OUT, "sprint1-daily.json"), "w"), indent=1)
x = list(range(len(rows)))
plt.figure(figsize=(8, 4.2))
plt.plot(x, [r["ideal"] for r in rows], "--", color="#888", label="Kế hoạch (lý tưởng)")
plt.plot(x, [r["remaining"] for r in rows], "-o", color="#d9480f", label="Thực tế (SWP còn lại)")
plt.xticks(x, ["Bắt đầu"] + DAYS, rotation=45)
plt.ylabel("SWP còn lại")
plt.title(f"Burndown Sprint 1 (giả lập) — cam kết {total} SWP, còn {rows[-1]['remaining']} SWP")
plt.grid(alpha=0.3)
plt.legend()
plt.tight_layout()
plt.savefig(os.path.join(OUT, "burndown-sprint1.png"), dpi=120)
print(json.dumps(rows, ensure_ascii=False))
