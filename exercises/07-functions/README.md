# Exercise 07: Functions

**Suggested time: 60 minutes**

## helpers.py (everyone, first)
Write three functions. The file has tests at the bottom: run it, and when all your functions
work it prints `All helper tests passed.`

```powershell
python exercises/07-functions/helpers.py
```

- `bytes_to_human(num_bytes)`: `2048` → `"2.0 KB"`, `5368709120` → `"5.0 GB"`
- `disk_status(free_pct, warn=25, crit=10)`: `"OK"`, `"WARNING"` or `"CRITICAL"`
- `is_valid_ipv4(text)`: `True` for `"10.0.0.1"`; `False` for `"256.1.1.1"`, `"10.0.0"`, `"10.0.0.x"`, `""`

## 02_use_helpers.py
Import your three functions with `from helpers import ...` and print a report for the
servers in the file: hostname, IP (or `INVALID IP`), free and total size in human units,
and status.

**Stretch:** production servers use a stricter policy: warn below 30 %, critical below 15 %.
Use keyword arguments.

## 03_refactor.py
This script works, but the same 6 lines are copied three times with small changes. Turn the
repeated part into a function with parameters, so the script calls it three times. The output
must stay exactly the same.

**Stretch:** make the function **return** the line instead of printing it, and print a total
at the end.

## 04_scope_puzzles.py
Five short puzzles about local and global names, defaults and mutable arguments. For each:
predict the output, run it, and write one sentence explaining what happened.

## 05_flexible_args.py
Write `make_report_line(host, *values, sep=" | ", upper=False)` that joins a host and any
number of values into one line. `sep` and `upper` must be **keyword-only**.

```python
make_report_line("web01", "OK", "11%")               # 'web01 | OK | 11%'
make_report_line("web01", "OK", sep=", ", upper=True) # 'WEB01, OK'
```

**Stretch:** write `add_tag(tag, tags=None)` without the mutable-default bug.
