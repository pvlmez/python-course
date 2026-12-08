# Optional exercise B: Text and log processing

**Suggested time: 45 minutes**

All three exercises read the same log files in `data/logs`. `logparse.py` already has two
helpers you can import: `parse_line(line)` and `read_events()`. Read it first. (It is
the code from the slides.)

```python
from logparse import read_events
events = read_events()      # a list of dicts: date, time, level, component, message
```

## 01_level_counts.py
Print a table with one row per day and the number of INFO, WARNING and ERROR events.

```text
Date             INFO  WARNING    ERROR
2026-11-02        144       25       11
...
```

**Stretch:** which hour of the day (00 to 23) has the most events, across all days?

## 02_failed_logins.py
Failed logins look like `Failed login for user ujansen from 203.0.113.45`. Use a regular
expression with two groups to pull out the user and the IP. Print:
- the total number of failed logins
- the top 5 source IPs, marked `internal` (starts with `10.`) or `EXTERNAL`
- the top 5 targeted users

**Stretch:** print a "block list": external IPs with 3 or more failures, comma separated.

## 03_error_report.py
Write `output/error_report.txt` with: a title, when it was generated, the date range,
the total number of errors, errors per component, errors per message, and then every
error line. Print the first part of the report to the screen as well.
