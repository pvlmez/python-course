# Exercise 08: Errors and debugging

**Suggested time: 60 minutes**

## 01_fix_me.py
The script has six bugs. Run it, read the **last line** of the error first, fix that one bug,
and run again. Some bugs stop the script before it starts (syntax errors); others only appear
when that line runs; one gives wrong output with no error at all.

Expected output when fixed:
```
PROD-WEB01: WARNING (11%)
PROD-FS02: CRITICAL (4%)
TEST-APP03: OK (85%)
1 critical server(s)
```

## 02_read_tracebacks.md
Five tracebacks. For each one, write down: the exception type, the file and line where it
happened, and the most likely fix. Don't run anything: practise reading.

## 03_safe_input.py
Write `ask_int(prompt, minimum=None, maximum=None)` that keeps asking until the user types a
whole number in range, and `ask_yes_no(prompt)` that accepts y/yes/n/no in any case and
returns `True` or `False`.

## 04_parse_records.py
A list of raw lines like `"PROD-WEB01,11"` (hostname, free %). Some are broken. Parse them
all: keep the good ones as `(hostname, int)` tuples, and for each bad one print the line
number, the line and why it failed. The script must never crash.

## 05_validate.py
Write `validate_server(record)` that **raises** an exception with a clear message for a bad
record: missing key (`KeyError`), non-numeric RAM (`ValueError`), RAM not positive
(`ValueError`), environment not one of prod/test/dev (`ValueError`). Then use it in a loop
that reports bad records and carries on.

## 06_debugger.py
The script runs without errors but the average is wrong. Don't add `print` calls: set a
breakpoint in VS Code (click left of the line number), press F5, step with F10 and watch the
variables until you see the problem.
