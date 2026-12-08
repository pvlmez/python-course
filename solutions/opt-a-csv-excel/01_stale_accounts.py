# Exercise A.1: stale accounts report (solution)
# Run from the repository root:  python solutions/opt-a-csv-excel/01_stale_accounts.py

import csv
from datetime import datetime
from pathlib import Path

USERS_CSV = Path("data/users.csv")
OUTPUT = Path("output/stale_accounts.csv")
DAYS = 90
TODAY = datetime(2026, 12, 7)   # fixed for the course; use datetime.now() for real

with open(USERS_CSV, newline="", encoding="utf-8") as f:
    users = list(csv.DictReader(f))

stale = []
for u in users:
    if u["enabled"] != "True":
        continue                                  # disabled accounts are fine
    if u["last_login"]:
        last = datetime.strptime(u["last_login"], "%Y-%m-%d %H:%M")
        days_inactive = (TODAY - last).days
    else:
        days_inactive = None                      # never logged in
    if days_inactive is None or days_inactive > DAYS:
        stale.append({
            "username": u["username"],
            "full_name": u["full_name"].strip(),
            "department": u["department"],
            "last_login": u["last_login"] or "never",
            "days_inactive": "" if days_inactive is None else days_inactive,
        })

# Stretch: most inactive first, "never" at the top
stale.sort(key=lambda r: r["days_inactive"] if r["days_inactive"] != "" else 10**6, reverse=True)

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
with open(OUTPUT, "w", newline="", encoding="utf-8-sig") as f:   # utf-8-sig: Excel-friendly
    writer = csv.DictWriter(f, fieldnames=["username", "full_name", "department",
                                           "last_login", "days_inactive"])
    writer.writeheader()
    writer.writerows(stale)

print(f"Checked {len(users)} users, {len(stale)} enabled account(s) inactive for more than {DAYS} days.")
print(f"Written to {OUTPUT}")
