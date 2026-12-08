# Exercise 10.2: folder report (solution)
from collections import Counter
from pathlib import Path

folder = Path("data/messy_downloads")

counts = Counter()
sizes = Counter()
files = [p for p in folder.iterdir() if p.is_file()]
for p in files:
    ext = p.suffix.lower() or "(none)"
    counts[ext] += 1
    sizes[ext] += p.stat().st_size

print(f"{'Ext':<8} {'Files':>5} {'KB':>8}")
for ext, total in sizes.most_common():
    print(f"{ext:<8} {counts[ext]:>5} {total / 1024:>8.1f}")
print(f"{'TOTAL':<8} {len(files):>5} {sum(sizes.values()) / 1024:>8.1f}")

print("\nLargest files:")
for p in sorted(files, key=lambda p: p.stat().st_size, reverse=True)[:3]:
    print(f"  {p.stat().st_size:>7,} bytes  {p.name}")
