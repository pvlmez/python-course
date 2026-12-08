# Exercise 09.2: dates (solution)
# Run from the repository root:  python solutions/09-modules-pip/02_dates.py

import csv
from datetime import datetime, timedelta

TODAY = datetime(2026, 12, 7)          # fixed so everyone gets the same answers

with open("data/users.csv", newline="") as f:
    users = list(csv.DictReader(f))     # each user is a dict of strings

FMT = "%Y-%m-%d %H:%M"

# 1: days since last login, first 5 users
for user in users[:5]:
    last = datetime.strptime(user["last_login"], FMT)
    print(f"{user['username']:<10} {(TODAY - last).days:>4} days")

# 2: not seen for 30+ days
cutoff = TODAY - timedelta(days=30)
stale = []
never = []
for user in users:
    if not user["last_login"]:              # empty string: never logged in
        never.append(user["username"])
    elif datetime.strptime(user["last_login"], FMT) < cutoff:
        stale.append(user["username"])
print(f"\n{len(stale)} users not seen since {cutoff:%Y-%m-%d}:")
print(", ".join(stale))
print(f"{len(never)} users have never logged in: {', '.join(never)}")

# 3: formatting
print()
print(cutoff.strftime("%d/%m/%Y"))
print(cutoff.strftime("%A %d %B %Y"))
