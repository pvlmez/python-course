# Exercise C.3: load a CSV into the database, join, and export (solution)
# Run from the repository root:  python solutions/opt-c-sqlite/03_load_and_export.py

import csv
import shutil
import sqlite3
from pathlib import Path

SOURCE_DB = Path("data/helpdesk.db")
WORK_DB = Path("output/helpdesk_work.db")      # work on a copy, keep the original clean
EXPORT = Path("output/tickets_by_department.csv")

WORK_DB.parent.mkdir(parents=True, exist_ok=True)
shutil.copy2(SOURCE_DB, WORK_DB)

con = sqlite3.connect(WORK_DB)

# 1. Create a users table and load users.csv into it
con.execute("""
    CREATE TABLE IF NOT EXISTS users (
        username   TEXT PRIMARY KEY,
        full_name  TEXT,
        department TEXT,
        enabled    INTEGER
    )
""")
CANONICAL = {"finance": "Finance", "hr": "HR", "it": "IT", "sales": "Sales",
             "operations": "Operations", "legal": "Legal"}


def clean_department(value):
    return CANONICAL.get(value.strip().lower(), value.strip())


with open("data/users.csv", newline="", encoding="utf-8") as f:
    rows = [
        (r["username"], r["full_name"].strip(), clean_department(r["department"]),
         1 if r["enabled"] == "True" else 0)
        for r in csv.DictReader(f)
    ]
con.executemany("INSERT OR REPLACE INTO users VALUES (?, ?, ?, ?)", rows)
con.commit()
print(f"Loaded {len(rows)} users into {WORK_DB}")

# 2. Tickets per department, split by open vs closed
cur = con.execute("""
    SELECT u.department,
           COUNT(*) AS total,
           SUM(CASE WHEN t.status IN ('Open', 'In Progress') THEN 1 ELSE 0 END) AS open,
           SUM(CASE WHEN t.priority IN ('High', 'Critical') THEN 1 ELSE 0 END) AS high_or_critical
    FROM tickets t
    JOIN users u ON u.username = t.requester
    GROUP BY u.department
    ORDER BY total DESC
""")
headers = [col[0] for col in cur.description]
results = cur.fetchall()

# 3. Export to CSV
with open(EXPORT, "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(headers)
    writer.writerows(results)

print("".join(f"{h:>18}" for h in headers))
for r in results:
    print("".join(f"{v:>18}" for v in r))
print(f"Exported to {EXPORT}")

# Stretch: tickets raised by disabled users that are still open
n = con.execute("""
    SELECT COUNT(*) FROM tickets t JOIN users u ON u.username = t.requester
    WHERE u.enabled = 0 AND t.status IN ('Open', 'In Progress')
""").fetchone()[0]
print(f"{n} open ticket(s) raised by disabled accounts")
con.close()
