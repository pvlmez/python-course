# Exercise B.3: error report
# Run from the repository root:  python exercises/opt-b-text-logs/03_error_report.py

from collections import Counter
from datetime import datetime
from pathlib import Path

from logparse import read_events

OUTPUT = Path("output/error_report.txt")

# TODO: errors = only the events with level "ERROR"

# TODO: count errors by component and by message (Counter)

# TODO: build a list of lines for the report:
#   ERROR REPORT
#   Generated: <now>
#   Period:    <first date> to <last date>
#   Total errors: N
#   (blank line)
#   By component: ...
#   By message: ...
#   All errors: ...

# TODO: write the lines to OUTPUT (joined with "\n") and print the first part
