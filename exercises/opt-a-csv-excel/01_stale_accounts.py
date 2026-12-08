# Exercise A.1: stale accounts report
# Run from the repository root:  python exercises/opt-a-csv-excel/01_stale_accounts.py

import csv
from datetime import datetime
from pathlib import Path

USERS_CSV = Path("data/users.csv")
OUTPUT = Path("output/stale_accounts.csv")
DAYS = 90
TODAY = datetime(2026, 12, 7)   # fixed for the course; use datetime.now() for real

# TODO: read USERS_CSV with csv.DictReader into a list called users
#       (remember newline="" and encoding="utf-8")

stale = []

# TODO: for each user:
#   - skip if enabled is not "True"
#   - work out days_inactive (None if last_login is empty)
#   - if never logged in, or days_inactive > DAYS, append a dict with
#     username, full_name (stripped), department, last_login (or "never"), days_inactive

# TODO: create the output folder, then write stale to OUTPUT with csv.DictWriter

# TODO: print how many users were checked and how many are stale
