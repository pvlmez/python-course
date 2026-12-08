# Exercise B.2: failed logins
# Run from the repository root:  python exercises/opt-b-text-logs/02_failed_logins.py

import re
from collections import Counter

from logparse import read_events

# TODO: write a pattern with two named groups, user and ip, for:
#       "Failed login for user ujansen from 203.0.113.45"
FAILED = re.compile(r"TODO")

ips = Counter()
users = Counter()

# TODO: for each event, search the message; if it matches, count the ip and the user

# TODO: print the total, the top 5 IPs (internal / EXTERNAL) and the top 5 users
