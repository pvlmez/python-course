# Python cheat sheet

Keep this open while you work. Everything here is covered in the core modules unless
marked *(optional module)*.

## Basics

| What | Python |
|---|---|
| Comment | `# like this` |
| Assign | `count = 5` |
| Several at once | `host, port = "web01", 443` |
| Print | `print("Total:", total)` |
| Ask the user | `name = input("Name: ")` (always returns a `str`) |
| Blocks | A colon `:` then indent 4 spaces |
| Help | `help(str.split)`, `dir(my_list)`, `type(x)` |

## Numbers and operators

| What | Python | Result |
|---|---|---|
| Divide | `7 / 2` | `3.5` (always a `float`) |
| Whole-number divide | `7 // 2` | `3` |
| Remainder | `7 % 2` | `1` |
| Power | `2 ** 10` | `1024` |
| Round | `round(3.14159, 2)` | `3.14` |
| Augmented assignment | `total += 5` | same as `total = total + 5` |
| Compare | `==  !=  <  <=  >  >=` | `True` / `False` |
| Chain | `0 <= pct <= 100` | |
| Logic | `and`, `or`, `not` | |
| Membership | `"x" in text`, `key in d`, `item not in lst` | |
| Nothing | `x is None` | |

## Converting types

| From → to | Python |
|---|---|
| Text → whole number | `int("42")` |
| Text → decimal | `float("3.5")` |
| Anything → text | `str(42)` |
| Text → list of parts | `"a,b,c".split(",")` |
| List → text | `", ".join(names)` |
| Any → `True`/`False` | `bool(x)` (`0`, `""`, `[]`, `{}`, `None` are false) |

## Strings

| What | Python |
|---|---|
| Length | `len(s)` |
| First / last character | `s[0]`, `s[-1]` |
| Slice | `s[:3]`, `s[-3:]`, `s[2:5]` |
| Case | `s.upper()`, `s.lower()`, `s.title()` |
| Remove spaces | `s.strip()`, `s.lstrip()`, `s.rstrip()` |
| Starts / ends with | `s.startswith("PROD")`, `s.endswith(".log")` |
| Find | `"err" in s`, `s.find("err")` (`-1` if missing), `s.count("x")` |
| Replace | `s.replace("old", "new")` |
| Split | `s.split()` (on whitespace), `s.split(",")`, `s.split("=", 1)` |
| Join | `"-".join(parts)` |
| Test | `s.isdigit()`, `s.isalpha()` |
| Multi-line | `"""..."""` |
| Windows paths | `r"C:\temp\new"` (raw string) |

Strings never change: methods return a **new** string. `s = s.strip()`

## f-strings

| Code | Result |
|---|---|
| `f"{host} is up"` | `web01 is up` |
| `f"{pct:.1f}%"` | `12.3%` |
| `f"{n:,}"` | `1,234,567` |
| `f"{0.123:.0%}"` | `12%` |
| `f"{host:<10}"`, `f"{n:>8}"`, `f"{x:^6}"` | left, right, centre in a width |
| `f"{n:05}"` | `00042` |
| `f"{when:%Y-%m-%d}"` | `2026-12-07` |
| `f"{total=}"` | `total=42` (handy for debugging) |

## Lists

| What | Python |
|---|---|
| Create | `servers = ["web01", "db02"]`, `empty = []` |
| Index / slice | `servers[0]`, `servers[-1]`, `servers[1:3]` |
| Add | `servers.append("x")`, `servers.insert(0, "x")`, `servers.extend(more)` |
| Remove | `servers.remove("x")`, `servers.pop()`, `servers.pop(0)`, `del servers[0]` |
| Change | `servers[0] = "web09"` |
| Size, total, smallest, largest | `len(nums)`, `sum(nums)`, `min(nums)`, `max(nums)` |
| Sort in place | `servers.sort()`, `servers.sort(reverse=True)` |
| Sorted copy | `sorted(servers)`, `sorted(rows, key=lambda r: r["size"])` |
| Position / count | `servers.index("db02")`, `servers.count("db02")` |
| Copy | `copy = servers.copy()` (`b = a` does **not** copy) |

## Tuples and unpacking

```python
point = ("web01", 443)            # fixed record; can't be changed
host, port = point                # unpacking
first, *rest = [1, 2, 3, 4]       # first = 1, rest = [2, 3, 4]
a, b = b, a                       # swap
```

## Dictionaries

| What | Python |
|---|---|
| Create | `srv = {"host": "web01", "ram_gb": 64}` |
| Read | `srv["host"]` (`KeyError` if missing) |
| Read safely | `srv.get("os", "unknown")` |
| Add / change | `srv["os"] = "RHEL 9"` |
| Remove | `del srv["os"]`, `srv.pop("os", None)` |
| Has key? | `"os" in srv` |
| Loop | `for key, value in srv.items():` |
| Keys / values | `srv.keys()`, `srv.values()` |
| Merge | `srv.update(other)`, `merged = a \| b` |
| Count things | `from collections import Counter`; `Counter(items).most_common(3)` |
| Group things | `groups.setdefault(key, []).append(item)` |

## Sets

```python
seen = {"web01", "db02"}
seen.add("web01")                 # no duplicates
a | b    # in either        a & b    # in both
a - b    # in a, not in b   a ^ b    # in one only
unique = set(names)
```

## Control flow

```python
if pct < 10:
    status = "CRITICAL"
elif pct < 25:
    status = "WARNING"
else:
    status = "OK"

label = "LOW" if pct < 20 else "OK"          # conditional expression

for host in servers:                          # each item
for i, host in enumerate(servers, start=1):   # with a number
for host, ip in zip(hosts, ips):              # two lists side by side
for n in range(5):                            # 0, 1, 2, 3, 4
for key, value in d.items():                  # dict pairs

while attempts < 3:                           # repeat while true
    ...
break        # leave the loop now
continue     # skip to the next item

match command:
    case "start" | "run":
        ...
    case _:
        ...
```

## Comprehensions

```python
names  = [s["host"] for s in servers]                       # transform
low    = [s for s in servers if s["free"] < 20]             # filter
by_ip  = {s["ip"]: s for s in servers}                      # dict
envs   = {s["env"] for s in servers}                        # set
total  = sum(s["ram"] for s in servers)                     # generator
any(s["free"] < 10 for s in servers)                        # at least one?
all(s["patched"] for s in servers)                          # every one?
max(servers, key=lambda s: s["ram"])                        # item with the largest value
```

## Functions

```python
def disk_status(free_pct, warn=25, crit=10):
    """Return OK, WARNING or CRITICAL."""
    if free_pct < crit:
        return "CRITICAL"
    if free_pct < warn:
        return "WARNING"
    return "OK"

disk_status(20)                    # positional
disk_status(20, warn=30)           # keyword
def report(host, *values, sep=" | "):   # any number of values; sep is keyword-only
def connect(**options):                  # any keyword arguments, as a dict
def add(tag, tags=None):                 # never use [] as a default
    if tags is None:
        tags = []
```

A function without `return` returns `None`. Names assigned inside a function are local.

## Errors

```python
try:
    days = int(text)
except ValueError:
    print("Not a number")
except (KeyError, IndexError) as e:
    print("Problem:", e)
else:
    print("Worked")                # only if no exception
finally:
    print("Always runs")

raise ValueError(f"free_pct must be 0-100, got {pct}")
```

| Exception | Usual cause |
|---|---|
| `SyntaxError` | Missing `:`, bracket or quote; bad indentation |
| `NameError` | Typo in a name, or used before it was assigned |
| `TypeError` | Wrong type: `"5" + 1`, `len(5)`, wrong number of arguments |
| `ValueError` | Right type, bad value: `int("abc")` |
| `KeyError` | Dict has no such key |
| `IndexError` | List position past the end |
| `AttributeError` | Method doesn't exist for this type: `None.strip()` |
| `FileNotFoundError` | Wrong path, or running from the wrong folder |

Read a traceback **from the bottom**: the last line says what, the line above says where.

## Modules, venv and pip

```python
import math                        # math.ceil(2.1)
from pathlib import Path           # Path("data")
import datetime as dt              # dt.date.today()

if __name__ == "__main__":         # run only when executed, not when imported
    main()
```

```powershell
python -m venv .venv                         # create
.\.venv\Scripts\Activate.ps1                 # activate (PowerShell)
python -m pip install openpyxl               # install
python -m pip freeze > requirements.txt      # record versions
python -m pip install -r requirements.txt    # reinstall them
```

## Dates and times

```python
from datetime import datetime, date, timedelta
now = datetime.now()
d = datetime.strptime("2026-11-02 09:15", "%Y-%m-%d %H:%M")   # text -> datetime
d.strftime("%d/%m/%Y %H:%M")                                  # datetime -> text
age = now - d                     # timedelta; age.days, age.total_seconds()
cutoff = now - timedelta(days=90)
```

`%Y` year, `%m` month, `%d` day, `%H` hour, `%M` minute, `%S` second, `%A` weekday, `%B` month name.

## Files and folders

```python
from pathlib import Path
import shutil

p = Path("data") / "logs" / "app.log"
p.name, p.stem, p.suffix, p.parent        # 'app.log', 'app', '.log', data/logs
p.exists(), p.is_file(), p.is_dir()
p.stat().st_size, p.stat().st_mtime       # bytes, last modified (seconds)
Path(__file__).resolve().parent           # the folder this script is in

text = p.read_text(encoding="utf-8")      # whole file
with open(p, encoding="utf-8") as f:      # line by line
    for line in f:
        line = line.rstrip("\n")

with open("out.txt", "w", encoding="utf-8") as f:   # "a" to append
    f.write("hello\n")

for item in Path("data").iterdir(): ...   # one level
for log in Path("data").glob("*.log"): ...
for f in Path("data").rglob("*.csv"): ...  # all subfolders

Path("output/reports").mkdir(parents=True, exist_ok=True)
shutil.copy2(src, dst); shutil.move(src, dst); p.unlink(); shutil.rmtree(folder)
```

Always **dry-run** first: print what you would do, then do it.

## Optional modules

```python
import csv                                        # A: CSV
with open("users.csv", newline="", encoding="utf-8") as f:
    rows = list(csv.DictReader(f))
with open("out.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=["user", "days"]); w.writeheader(); w.writerows(rows)

from openpyxl import load_workbook, Workbook      # A: Excel
ws = load_workbook("inventory.xlsx", data_only=True)["Laptops"]
for row in ws.iter_rows(min_row=2, values_only=True): ...

import re                                         # B: regular expressions
m = re.search(r"user (\w+) from ([\d.]+)", line)
if m: user, ip = m.groups()

import sqlite3                                    # C: databases
con = sqlite3.connect("helpdesk.db")
rows = con.execute("SELECT * FROM tickets WHERE status = ?", (status,)).fetchall()

import argparse, logging, sys                     # D: command-line scripts
parser = argparse.ArgumentParser(); parser.add_argument("csv_file"); args = parser.parse_args()
logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
sys.exit(1)

import subprocess, json                           # E: system
r = subprocess.run(["ping", "-n", "1", host], capture_output=True, text=True)
config = json.loads(Path("config.json").read_text())
```
