# Exercise 09.2: dates
# Run from the repository root:  python exercises/09-modules-pip/02_dates.py

import csv
from datetime import datetime, timedelta

TODAY = datetime(2026, 12, 7)          # fixed so everyone gets the same answers

with open("data/users.csv", newline="") as f:
    users = list(csv.DictReader(f))     # each user is a dict of strings

# TODO 1: for the first 5 users, parse last_login with
#         datetime.strptime(text, "%Y-%m-%d %H:%M") and print username and days since login
#         ((TODAY - last_login).days)

# TODO 2: cutoff = TODAY - timedelta(days=30)
#         print the usernames of everyone whose last login is before the cutoff, and a count.
#         Careful: some users have never logged in (last_login is ""). List them separately.

# TODO 3: print the cutoff as "07/11/2026" and as "Saturday 07 November 2026"
