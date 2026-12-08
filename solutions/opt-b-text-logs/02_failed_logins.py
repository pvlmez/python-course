# Exercise B.2: failed logins (solution)
# Run from the repository root:  python solutions/opt-b-text-logs/02_failed_logins.py

import re
from collections import Counter

from logparse import read_events

FAILED = re.compile(r"Failed login for user (?P<user>\w+) from (?P<ip>\d+\.\d+\.\d+\.\d+)")

ips = Counter()
users = Counter()
for e in read_events():
    m = FAILED.search(e["message"])
    if m:
        ips[m["ip"]] += 1
        users[m["user"]] += 1

print(f"{sum(ips.values())} failed logins\n")

print("Top 5 source IPs:")
for ip, n in ips.most_common(5):
    origin = "internal" if ip.startswith("10.") else "EXTERNAL"
    print(f"  {ip:<16}{n:>4}  {origin}")

print("\nTop 5 targeted users:")
for user, n in users.most_common(5):
    print(f"  {user:<16}{n:>4}")

# Stretch: external IPs with 3 or more failures, ready for a firewall block list
block = sorted(ip for ip, n in ips.items() if not ip.startswith("10.") and n >= 3)
print("\nSuggested block list:", ", ".join(block))
