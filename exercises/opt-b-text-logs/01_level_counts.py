# Exercise B.1: count log levels per day
# Run from the repository root:  python exercises/opt-b-text-logs/01_level_counts.py

from collections import Counter

from logparse import read_events

events = read_events()
print(f"{len(events)} events read\n")

LEVELS = ["INFO", "WARNING", "ERROR"]

# TODO: build by_day: a dict of date -> Counter of levels
#       hint: by_day.setdefault(e["date"], Counter())[e["level"]] += 1
by_day = {}

# TODO: print the header and one row per day (sorted)
