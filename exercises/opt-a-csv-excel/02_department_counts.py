# Exercise A.2: clean and count departments

import csv
from collections import Counter

with open("data/users.csv", newline="", encoding="utf-8") as f:
    users = list(csv.DictReader(f))

# TODO: print the sorted set of raw department values. What is wrong?

# TODO: write clean_department(value) that fixes spaces and case
#       hint: a dict like {"finance": "Finance", "hr": "HR", ...} keeps "HR" and "IT" in capitals


# TODO: count users per cleaned department with Counter, print most common first, then a TOTAL
