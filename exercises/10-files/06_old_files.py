# Exercise 10.6: report old files (do NOT delete anything)
import time
from pathlib import Path

FOLDER = Path("data/messy_downloads")
DAYS = 30

# TODO: now = time.time(); a file's age in days is (now - p.stat().st_mtime) / 86400
# TODO: collect (age_days, path) for files older than DAYS
# TODO: print them oldest first with age and size, then a count and total size
# Stretch: if a number was given on the command line (sys.argv), use it for DAYS
