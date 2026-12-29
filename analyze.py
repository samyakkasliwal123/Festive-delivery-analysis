"""Load the CSV files into SQLite, run queries.sql, test the key gaps and draw the charts."""
import math
import re
import sqlite3
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).parent
db = sqlite3.connect(":memory:")
for name in ["customers", "orders", "complaints", "nps"]:
    pd.read_csv(ROOT / "data" / f"{name}.csv").to_sql(name, db, index=False)

parts = re.split(r"^-- name: (\w+)\n", (ROOT / "queries.sql").read_text(), flags=re.M)[1:]
results = {}
for name, sql in zip(parts[::2], parts[1::2]):
    if name == "delivered":
        db.executescript(sql)
        continue
    results[name] = pd.read_sql(sql.strip().rstrip(";"), db)
    print(f"\n## {name}\n{results[name].to_string(index=False)}")


def two_proportion_test(x1, n1, x2, n2):
    """Return the gap in percentage points, its 95% interval and a two-sided p-value."""
    p1, p2, pooled = x1 / n1, x2 / n2, (x1 + x2) / (n1 + n2)
    z = (p1 - p2) / math.sqrt(pooled * (1 - pooled) * (1 / n1 + 1 / n2))
    half = 1.96 * math.sqrt(p1 * (1 - p1) / n1 + p2 * (1 - p2) / n2)
    return [round(float(100 * v), 1) for v in (p1 - p2, p1 - p2 - half, p1 - p2 + half)], math.erfc(abs(z) / math.sqrt(2))


c = results["by_courier"].set_index("courier")
rest = c.drop("Courier B").sum()
r = results["repeat_after_first_order"].set_index("is_late")
print("\n## tests (gap in points, 95% interval, p-value)")
print("Late rate, Courier B vs others:", two_proportion_test(c.late["Courier B"], c.delivered["Courier B"], rest.late, rest.delivered))
print("Return within 45 days, on time vs late:", two_proportion_test(r.returned[0], r.customers[0], r.returned[1], r.customers[1]))

INK, GREY, RED = "#1f2937", "#9ca3af", "#c2410c"
plt.rcParams.update({"font.size": 12, "text.color": INK, "axes.labelcolor": INK, "axes.spines.top": False, "axes.spines.right": False})


def bars(ax, labels, values, colors, title):
    drawn = ax.bar(labels, values, color=colors, width=.6)
    ax.bar_label(drawn, fmt="%.1f%%", padding=3)
    ax.set_title(title, loc="left", fontsize=13, fontweight="bold", pad=18)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)


t = results["by_tier_courier"].sort_values("courier")
fig, axes = plt.subplots(1, 2, figsize=(10, 4), sharey=True)
for ax, tier in zip(axes, ["Tier-1", "Tier-2"]):
    s = t[t.tier == tier]
    bars(ax, s.courier, s.late_pct, [RED if x == "Courier B" else GREY for x in s.courier], f"{tier}: late deliveries")
fig.tight_layout()
fig.savefig(ROOT / "charts" / "late_by_courier.png", dpi=160)

fig, axes = plt.subplots(1, 2, figsize=(10, 4))
k = results["complaints_by_late"]
bars(axes[0], ["On time", "Late"], k.complaint_pct, [GREY, RED], "Orders with a complaint")
bars(axes[1], ["On time", "Late"], r.returned_pct, [GREY, RED], "Customers who ordered again in 45 days")
fig.tight_layout()
fig.savefig(ROOT / "charts" / "effect_of_late_delivery.png", dpi=160)
