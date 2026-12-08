# Exercise A.2: clean and count departments (solution)

import csv
from collections import Counter

with open("data/users.csv", newline="", encoding="utf-8") as f:
    users = list(csv.DictReader(f))

# Look at the raw values first: spot the dirty data
raw = Counter(u["department"] for u in users)
print("Raw values:", sorted(raw))

# Clean: strip spaces and use one consistent spelling per department
CANONICAL = {"finance": "Finance", "hr": "HR", "it": "IT", "sales": "Sales",
             "operations": "Operations", "legal": "Legal"}


def clean_department(value):
    key = value.strip().lower()
    return CANONICAL.get(key, value.strip())


counts = Counter(clean_department(u["department"]) for u in users)
print(f"\n{'Department':<12}{'Users':>6}")
for dept, n in counts.most_common():
    print(f"{dept:<12}{n:>6}")
print(f"{'TOTAL':<12}{sum(counts.values()):>6}")

# Stretch: enabled vs disabled per department
print(f"\n{'Department':<12}{'Enabled':>8}{'Disabled':>9}")
for dept in sorted(counts):
    rows = [u for u in users if clean_department(u["department"]) == dept]
    enabled = sum(1 for u in rows if u["enabled"] == "True")
    print(f"{dept:<12}{enabled:>8}{len(rows) - enabled:>9}")
