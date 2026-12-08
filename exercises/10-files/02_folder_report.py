# Exercise 10.2: folder report
from pathlib import Path

folder = Path("data/messy_downloads")

# TODO: build two dicts keyed by extension (lowercase; "(none)" if p.suffix is ""):
#       counts[ext] = number of files, sizes[ext] = total bytes (p.stat().st_size)
# TODO: print one line per extension, largest total size first
# TODO: print the three largest files with their sizes
