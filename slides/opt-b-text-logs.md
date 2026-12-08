---
marp: true
theme: default
paginate: true
header: "Python for IT Automation"
footer: "Optional B: Text and log processing"
style: |
  section { font-size: 26px; }
  section.lead h1 { font-size: 56px; }
  code { background: #f3f3f3; }
  table { font-size: 22px; }
  img { display: block; margin: 0 auto; }
  section.compact { font-size: 22px; }
  section.compact pre { font-size: 17px; }
  blockquote { font-size: 22px; }
---

<!-- _class: lead -->
<!-- _paginate: false -->

# Optional module B
## Text and log processing

Turning walls of text into answers

---

# Our log format

```text
2026-11-02 06:06:06 INFO    [auth] User hgarcia logged in from 10.10.6.181
2026-11-02 06:07:54 WARNING [web] Certificate expires in 14 days
2026-11-02 07:41:12 WARNING [auth] Failed login for user ujansen from 203.0.113.45
2026-11-02 09:12:30 ERROR   [backup] Backup job failed: target not reachable
```

Date, time, level, `[component]`, message.

Questions we want answered:
- How many errors per component?
- Which IPs have the most failed logins?
- What happened between 09:00 and 10:00?

---

# Approach 1: split

```python
line = "2026-11-02 09:12:30 ERROR   [backup] Backup job failed: target not reachable"

parts = line.split(maxsplit=4)
# ['2026-11-02', '09:12:30', 'ERROR', '[backup]', 'Backup job failed: ...']

date, time, level, component, message = parts
component = component.strip("[]")     # 'backup'
```

`split()` with no argument splits on any run of spaces.
`maxsplit=4` keeps the message in one piece.

---

# Parse once, then query

```python
def parse_line(line):
    date, time, level, component, message = line.split(maxsplit=4)
    return {"date": date, "time": time, "level": level,
            "component": component.strip("[]"), "message": message}

events = []
for path in sorted(Path("data/logs").glob("*.log")):
    with open(path, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                events.append(parse_line(line))
```

Now `events` is a list of dicts. Everything from modules 04 to 06 works on it.

---

# The pipeline

![w:1000](img/log-pipeline.svg)

---

# Asking questions

```python
from collections import Counter

errors = [e for e in events if e["level"] == "ERROR"]
Counter(e["component"] for e in errors).most_common()
# [('backup', 13), ('mail', 12), ('web', 10), ('db', 10)]

morning = [e for e in events if "09:00:00" <= e["time"] < "10:00:00"]
```

Comparing `HH:MM:SS` text works because it sorts correctly. (So does `YYYY-MM-DD`.)

---

# Approach 2: regular expressions

A mini-language for **patterns** in text: "digits, then a dot, then digits..."

| Pattern | Matches |
|---|---|
| `\d` | a digit |
| `\d+` | one or more digits |
| `\w+` | a "word" (letters, digits, `_`) |
| `\s` | whitespace |
| `.` | any character |
| `[A-Z]` | one capital letter |
| `( )` | capture this part |

Always write patterns as raw strings: `r"\d+"`

---

# re in practice

```python
import re

line = "Failed login for user ujansen from 203.0.113.45"

m = re.search(r"user (\w+) from (\d+\.\d+\.\d+\.\d+)", line)
if m:
    user, ip = m.group(1), m.group(2)     # 'ujansen', '203.0.113.45'

re.findall(r"\d+\.\d+\.\d+\.\d+", text)   # every IP in the text
re.sub(r"\d+\.\d+\.\d+\.\d+", "x.x.x.x", line)   # mask IPs
```

`\.` means a literal dot (a plain `.` means "any character").

---

# Groups capture parts of a match

![w:1000](img/regex-groups.svg)

---

# Named groups read better

```python
LOGIN_FAILED = re.compile(
    r"Failed login for user (?P<user>\w+) from (?P<ip>[\d.]+)"
)

for e in events:
    m = LOGIN_FAILED.search(e["message"])
    if m:
        print(m["user"], m["ip"])
```

`re.compile` once, use many times.
Test patterns interactively at <https://regex101.com> (choose the Python flavour).

---

# Regex: keep it simple

> Some people, when confronted with a problem, think "I know, I'll use regular expressions." Now they have two problems.

- Try `in`, `startswith`, `split` first
- Use regex when the text has a pattern but not fixed positions
- Comment non-obvious patterns

---

# Exercise B

Folder: `exercises/opt-b-text-logs/`

| File | Task |
|---|---|
| `01_level_counts.py` | Count INFO / WARNING / ERROR per day |
| `02_failed_logins.py` | Top IPs and users with failed logins (regex) |
| `03_error_report.py` | Write a summary report of all errors to a text file |

**Suggested time: 45 minutes**
