# Exercise 10.3: collect ERROR lines from every log
from pathlib import Path

logs = Path("data/logs")
out = Path("output/all_errors.txt")

# TODO: make sure the output folder exists (out.parent.mkdir(...))
# TODO: open out for writing (with ... as dest)
#       for each .log file in sorted(logs.glob("*.log")):
#           open it, loop over the lines, write "FILENAME: line" for lines with "ERROR"
#           print how many lines came from that file
# TODO: print the total and where the file was written
