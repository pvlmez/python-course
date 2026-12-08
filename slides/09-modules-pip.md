---
marp: true
theme: default
paginate: true
header: "Python for IT Automation"
footer: "09 Modules, the standard library and pip"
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

# Module 09
## Modules, the standard library and pip

Using code that already exists, and organising your own

---

# In this module

- What a module is; the forms of `import`
- How Python finds modules
- A tour of the standard library
- Dates and times with `datetime`, in depth
- Writing your own modules; `if __name__ == "__main__":`
- Packages
- Virtual environments and `pip`
- `requirements.txt`

---

# A module is a .py file

- Every `.py` file is a module
- `import` runs it once and gives you access to its names
- Python ships with ~200 modules: the **standard library**
- Hundreds of thousands more on **pypi.org**, installed with `pip`

```python
import math
print(math.pi)           # 3.141592653589793
print(math.sqrt(2))      # 1.4142135623730951
```

---

# Forms of import

![w:950](img/import-forms.svg)

Prefer `import module` or `from module import name`.
Avoid `from module import *`: it's unclear where names came from.

---

# How Python finds a module

![w:1000](img/import-search.svg)

---

<!-- _class: compact -->

# The standard library: a tour

<style scoped>table { font-size: 18px; } td code { font-size: 16px; }</style>

| Module | For |
|---|---|
| `pathlib`, `shutil`, `os` | Files, folders, copying, moving (module 10) |
| `datetime`, `time` | Dates, times, durations, sleeping |
| `csv`, `json` | Reading and writing data files |
| `collections` | `Counter`, `defaultdict` (module 04) |
| `re` | Regular expressions (optional module B) |
| `sqlite3` | A built-in SQL database (optional module C) |
| `logging`, `argparse` | Logging and command-line arguments (optional module D) |
| `subprocess`, `zipfile` | Running commands, zip archives (optional module E) |
| `random`, `statistics`, `math` | Numbers |
| `getpass`, `socket`, `platform`, `sys` | Passwords, networking, system info |

Docs: <https://docs.python.org/3/library/>

---

# A few quick ones

```python
import random, statistics, platform, socket, getpass

random.choice(["WEB01", "DB02", "APP03"])     # pick one
random.randint(1, 6)                         # 1 to 6 inclusive
statistics.mean([11, 13, 85])                # 36.33...
statistics.median([11, 13, 85])              # 13
platform.system()                            # 'Windows'
platform.node()                              # this computer's name
socket.gethostbyname("localhost")            # '127.0.0.1'
getpass.getuser()                            # your login name
pw = getpass.getpass("Password: ")           # input without echo
```

---

# datetime: dates and times

```python
from datetime import date, datetime, timedelta

today = date.today()                  # 2026-12-08
now = datetime.now()                  # 2026-12-08 10:41:03.123456
release = date(2026, 12, 24)
stamp = datetime(2026, 11, 3, 8, 15)  # 2026-11-03 08:15:00

now.year, now.month, now.day, now.hour
now.weekday()                         # Monday is 0
```

- `date`: a calendar day. `datetime`: a day plus a time.
- They're objects with attributes and methods, not text

---

<!-- _class: compact -->

# Text to datetime and back

```python
from datetime import datetime

# parse: string -> datetime     (p for parse)
d = datetime.strptime("2026-11-03 08:15", "%Y-%m-%d %H:%M")

# format: datetime -> string    (f for format)
d.strftime("%d/%m/%Y")              # '03/11/2026'
d.strftime("%A %d %B %Y, %H:%M")    # 'Tuesday 03 November 2026, 08:15'
d.isoformat()                       # '2026-11-03T08:15:00'
datetime.fromisoformat("2026-11-03T08:15:00")
```

| Code | Meaning | Code | Meaning |
|---|---|---|---|
| `%Y` | 2026 | `%H` | hour 00-23 |
| `%m` | month 01-12 | `%M` | minute |
| `%d` | day 01-31 | `%S` | second |
| `%A` | Tuesday | `%B` | November |

---

# Date arithmetic with timedelta

```python
from datetime import datetime, timedelta

now = datetime(2026, 12, 8, 10, 0)
last_login = datetime(2026, 8, 1, 9, 12)

age = now - last_login               # datetime - datetime = timedelta
age.days                             # 129
age.total_seconds()                  # 11,148,480.0

cutoff = now - timedelta(days=90)    # datetime - timedelta = datetime
last_login < cutoff                  # True: inactive for more than 90 days

now + timedelta(hours=2, minutes=30)
```

Comparisons (`<`, `>`, `==`) work between datetimes directly.

---

# Worked example: inactive accounts

`examples/09-modules-pip/inactive.py`

```python
from datetime import datetime, timedelta

TODAY = datetime(2026, 12, 7)        # fixed for the course; use datetime.now()
cutoff = TODAY - timedelta(days=90)

last_logins = {"ujansen": "2026-12-06 14:37", "hgarcia": "2026-08-01 09:12",
               "pkhan": "2025-10-30 17:45", "rsilva": ""}

for user, text in last_logins.items():
    if not text:
        print(f"{user:<8} never logged in")
        continue
    when = datetime.strptime(text, "%Y-%m-%d %H:%M")
    flag = "INACTIVE" if when < cutoff else ""
    print(f"{user:<8} {(TODAY - when).days:>4} days ago  {flag}")
```

---

# time: pausing and timing

```python
import time

time.sleep(2)                     # wait 2 seconds

start = time.perf_counter()
do_the_work()
elapsed = time.perf_counter() - start
print(f"Took {elapsed:.2f} s")
```

---

# Your own modules

Put reusable functions in their own file:

```python
# helpers.py
def bytes_to_human(num_bytes):
    ...

def disk_status(free_pct, warn=25, crit=10):
    ...
```

Import them from a script **in the same folder**:

```python
# report.py
from helpers import bytes_to_human, disk_status
print(bytes_to_human(123_456_789))
```

---

# `if __name__ == "__main__":`

```python
# helpers.py
def bytes_to_human(num_bytes):
    ...

if __name__ == "__main__":
    # runs only when you run helpers.py directly,
    # NOT when another file imports it
    assert bytes_to_human(2048) == "2.0 KB"
    print("helpers.py self-test passed")
```

- Run directly: `__name__` is `"__main__"`
- Imported: `__name__` is `"helpers"`

Every script you write should put its main code under this check (or in a `main()` function called from it).

---

# The main() pattern

```python
"""Report servers with low disk space."""

from helpers import disk_status

SERVERS = [...]

def main():
    for srv in SERVERS:
        print(srv["hostname"], disk_status(srv["disk_free_pct"]))

if __name__ == "__main__":
    main()
```

Imports and constants at the top, functions in the middle, the call at the bottom.

---

# Packages: folders of modules

```text
it_tools/
    __init__.py          # marks the folder as a package (can be empty)
    disks.py
    network.py
report.py
```

```python
# report.py
from it_tools.disks import disk_status
from it_tools import network
network.ping("10.0.0.1")
```

Start with single modules. Make a package when you have several related ones.

---

# Naming collisions

```text
my_scripts/
    csv.py               # your file
    report.py            # does "import csv"
```

`report.py` imports **your** `csv.py`, not the standard library one, because the script's folder is searched first.

```text
AttributeError: module 'csv' has no attribute 'DictReader'
```

Never name your files after standard modules: `csv.py`, `json.py`, `random.py`, `logging.py`, `email.py`...

---

# Third-party packages and pip

![w:1000](img/venv-pip.svg)

---

# Virtual environments, step by step

```powershell
python -m venv .venv                     # 1. create (once per project)
.\.venv\Scripts\Activate.ps1             # 2. activate (each new terminal)
(.venv) PS> python -m pip install openpyxl   # 3. install into the venv
(.venv) PS> deactivate                   # 4. leave it
```

- Each project gets its own packages and versions: no conflicts
- Delete the `.venv` folder to start over; nothing else is affected
- Don't put `.venv` in Git or zip files; it can always be recreated

---

# pip commands

```powershell
python -m pip install requests             # latest version
python -m pip install "requests==2.32.3"   # an exact version
python -m pip install --upgrade requests
python -m pip uninstall requests
python -m pip list                         # what's installed
python -m pip show openpyxl                # details of one package
python -m pip freeze > requirements.txt    # record exact versions
python -m pip install -r requirements.txt  # install from the record
```

Use `python -m pip` rather than plain `pip`: it guarantees the pip of the Python you're running.

---

# requirements.txt

```text
openpyxl==3.1.5
requests==2.32.3
```

- One package per line, ideally with a pinned version
- Commit it with your code
- On another machine: create a venv, then `pip install -r requirements.txt`

Behind a proxy? `python -m pip install --proxy http://proxy.example.com:8080 openpyxl`

---

# Choosing a package

- Search <https://pypi.org>; check the project's homepage and docs
- Prefer well-known, maintained packages: recent releases, many users
- **Typos are dangerous**: fake packages with similar names exist. Copy the name from the official docs.
- Check whether your organisation has an approved list or an internal mirror

Popular for IT work: `requests` (web APIs), `openpyxl` (Excel), `pandas` (data), `paramiko` (SSH), `pyodbc` (SQL Server), `ldap3` (directories).

---

# Summary

- A module is a `.py` file; `import` runs it once and gives you its names
- The script's folder is searched first: never shadow standard modules
- The standard library covers files, dates, CSV, JSON, logging and much more
- `datetime`: `strptime` parses, `strftime` formats, `timedelta` does arithmetic
- Put reusable code in modules; guard script code with `if __name__ == "__main__":`
- One venv per project; `python -m pip install`; pin versions in `requirements.txt`

---

# Exercise 09

Folder: `exercises/09-modules-pip/`

| File | Task |
|---|---|
| `01_stdlib_tour.py` | Use `platform`, `getpass`, `random`, `statistics` and `math` |
| `02_dates.py` | Days since login, cutoff dates, formatting |
| `03_my_module/` | Move functions into `netutils.py` and import them |
| `04_main_guard.py` | Add a `main()` and `__name__` check, see the difference |
| `05_venv_pip.md` | Create a second venv, install, freeze, reinstall |

**Suggested time: 50 minutes**
