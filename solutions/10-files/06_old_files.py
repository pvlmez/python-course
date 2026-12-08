# Exercise 10.6: report old files (solution). Reports only: nothing is deleted.
import sys
import time
from pathlib import Path

FOLDER = Path("data/messy_downloads")
DAYS = int(sys.argv[1]) if len(sys.argv) > 1 else 30      # stretch

now = time.time()
old = []
for p in FOLDER.iterdir():
    if p.is_file():
        age_days = (now - p.stat().st_mtime) / 86400
        if age_days > DAYS:
            old.append((age_days, p))

old.sort(reverse=True)                                     # oldest first
total = 0
for age_days, p in old:
    size = p.stat().st_size
    total += size
    print(f"{age_days:>5.0f} days  {size:>7,} bytes  {p.name}")
print(f"{len(old)} files older than {DAYS} days, {total / 1024:.1f} KB in total")
