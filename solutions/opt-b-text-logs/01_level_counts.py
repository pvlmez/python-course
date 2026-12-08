# Exercise B.1: count log levels per day (solution)
# Run from the repository root:  python solutions/opt-b-text-logs/01_level_counts.py

from collections import Counter

from logparse import read_events

events = read_events()
print(f"{len(events)} events read\n")

LEVELS = ["INFO", "WARNING", "ERROR"]
by_day = {}
for e in events:
    by_day.setdefault(e["date"], Counter())[e["level"]] += 1

print(f"{'Date':<12}" + "".join(f"{lvl:>9}" for lvl in LEVELS))
for day in sorted(by_day):
    print(f"{day:<12}" + "".join(f"{by_day[day][lvl]:>9}" for lvl in LEVELS))

# Stretch: the busiest hour across all days
hours = Counter(e["time"][:2] for e in events)
hour, n = hours.most_common(1)[0]
print(f"\nBusiest hour: {hour}:00 to {hour}:59 with {n} events")
