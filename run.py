"""Loads the data into SQLite, runs every query in sql/, and saves the results and chart."""
import csv
import sqlite3
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

db = sqlite3.connect(":memory:")
for table in ("clicks", "inbox"):
    with open(f"data/{table}.csv", newline="") as f:
        rows = list(csv.reader(f))
    header, body = rows[0], rows[1:]
    db.execute(f"CREATE TABLE {table} ({', '.join(c + ' TEXT' for c in header)})")
    db.executemany(f"INSERT INTO {table} VALUES ({','.join('?' * len(header))})", body)

Path("results").mkdir(exist_ok=True)
answers = {}
for query in sorted(Path("sql").glob("*.sql")):
    cursor = db.execute(query.read_text())
    header = [c[0] for c in cursor.description]
    rows = cursor.fetchall()
    answers[query.stem] = rows
    with open(f"results/{query.stem}.csv", "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(header)
        writer.writerows(rows)
    print(f"\n{query.stem}")
    print(" | ".join(header))
    for row in rows:
        print(" | ".join(str(v) for v in row))

data = answers["04_clicks_people_inbox"]
names = [r[0] for r in data]
series = [("Clicks", 1, "#c3ccd6"), ("People", 2, "#6f9fd8"), ("Real enquiries", 3, "#1f4e8c")]
fig, ax = plt.subplots(figsize=(9, 4.6))
for n, (label, column, colour) in enumerate(series):
    spots = [y + (n - 1) * 0.27 for y in range(len(names))]
    values = [r[column] for r in data]
    ax.barh(spots, values, height=0.25, color=colour, label=label)
    for spot, value in zip(spots, values):
        ax.text(value + 3, spot, value, va="center", fontsize=8.5, color="#333")
ax.set_yticks(range(len(names)), names)
ax.invert_yaxis()
ax.spines[["top", "right", "bottom"]].set_visible(False)
ax.xaxis.set_visible(False)
ax.set_title("Clicks make every website look busier than it is", loc="left", fontsize=13, fontweight="bold")
ax.legend(frameon=False, loc="lower right")
fig.text(0.01, 0.01, "Practice data, September to October 2026", fontsize=8, color="#777")
fig.tight_layout(rect=(0, 0.03, 1, 1))
fig.savefig("results/chart.png", dpi=150)
