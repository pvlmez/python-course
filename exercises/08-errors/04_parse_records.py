# Exercise 08.4: parse messy records

raw_lines = [
    "PROD-WEB01,11",
    "PROD-FS02,4",
    "TEST-APP03",
    "DEV-APP04,eighty",
    "",
    "PROD-DB05, 23 ",
    "TEST-WEB06,12,extra",
]

good = []
# TODO: for each line (use enumerate(raw_lines, start=1) for line numbers):
#   - split on ","; there must be exactly 2 parts
#   - convert the second part to int (strip spaces first)
#   - good lines -> append (hostname, pct) to good
#   - bad lines  -> print "line N: 'TEXT' skipped: REASON" and carry on
#
# Then print how many were good and how many were skipped.
