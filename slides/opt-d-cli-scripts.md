---
marp: true
theme: default
paginate: true
header: "Python for IT Automation"
footer: "Optional D: Command-line scripts"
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

# Optional module D
## Command-line scripts

Arguments, logging, structure and exit codes

---

# From exercise to tool

A script that someone else can run needs:

1. **Inputs** without editing the code: command-line arguments
2. **A record** of what it did: logging
3. **Clear structure**: functions plus a `main()`
4. **Exit codes**: 0 = success, anything else = failure
5. **Paths that work** from any folder

---

# The shape of a command-line script

![w:1000](img/cli-structure.svg)

---

# A script skeleton

<!-- _class: compact -->

```python
"""Report enabled accounts with no login for N days."""

import argparse
import logging
import sys

log = logging.getLogger(__name__)


def main(argv=None):
    args = parse_args(argv)
    setup_logging(args.verbose)
    log.info("Starting")
    ...
    return 0


if __name__ == "__main__":
    sys.exit(main())
```

---

# sys.argv: the raw arguments

```python
# show_args.py
import sys
print(sys.argv)
```

```powershell
python show_args.py data/users.csv --days 60
['show_args.py', 'data/users.csv', '--days', '60']
```

Everything is a string, and you'd have to handle `--help`, defaults and errors yourself.
`argparse` does all of that.

---

# argparse

```python
def parse_args(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv_file", help="Path to users.csv")
    parser.add_argument("--days", type=int, default=90,
                        help="Inactivity threshold (default: 90)")
    parser.add_argument("--output", default="output/stale.csv")
    parser.add_argument("-v", "--verbose", action="store_true")
    return parser.parse_args(argv)
```

```powershell
python stale.py data/users.csv --days 60 -v
python stale.py --help          # help text for free
```

---

# argparse options worth knowing

| Option | Effect |
|---|---|
| `"name"` | Required positional argument |
| `"--name"` | Optional, `args.name` (dashes become underscores) |
| `type=int`, `type=Path` | Converts the text for you, with an error if it can't |
| `default=...` | Value when not given |
| `action="store_true"` | A flag: `True` if present |
| `choices=["csv", "xlsx"]` | Only these values allowed |
| `required=True` | Make an `--option` mandatory |
| `nargs="+"` | One or more values, as a list |

---

# Why logging instead of print?

| `print` | `logging` |
|---|---|
| Always shows | Levels: DEBUG, INFO, WARNING, ERROR, CRITICAL |
| Screen only | Screen **and** file, at the same time |
| No timestamp | Timestamp, level, source |
| Remove it when done | Turn detail up or down with a setting |

When a script runs unattended, the log file is your only witness.

---

# Setting up logging

```python
def setup_logging(verbose=False, log_file="output/stale.log"):
    logging.basicConfig(
        level=logging.DEBUG if verbose else logging.INFO,
        format="%(asctime)s %(levelname)-8s %(message)s",
        handlers=[
            logging.StreamHandler(),
            logging.FileHandler(log_file, encoding="utf-8"),
        ],
    )

log.debug("Read %d rows", len(rows))      # only with -v
log.info("Found %d stale accounts", n)
log.warning("Row %d has no last_login", i)
log.error("Could not open %s", path)
```

---

# Logging exceptions and exit codes

```python
try:
    rows = read_users(args.csv_file)
except FileNotFoundError:
    log.error("File not found: %s", args.csv_file)
    return 1
except Exception:
    log.exception("Unexpected error")    # logs the full traceback
    return 2
```

- `sys.exit(main())` turns `main`'s return value into the process **exit code**
- 0 means success; anything else means failure
- In PowerShell, check it with `$LASTEXITCODE` after the script runs

---

# Paths that work from anywhere

A script may be started from any folder.

```python
from pathlib import Path

HERE = Path(__file__).resolve().parent     # folder of this script
DEFAULT_OUTPUT = HERE / "output" / "stale.csv"
```

Use absolute paths, or paths built from `__file__`, for anything the script reads or writes by default.

---

# Running with the right Python

Activate the venv first, or call its Python directly:

```powershell
C:\Tools\stale\.venv\Scripts\python.exe C:\Tools\stale\stale.py C:\Data\users.csv --days 90
echo $LASTEXITCODE
```

Calling the venv's `python.exe` by its full path needs no activation, so it works from shortcuts, batch files and other tools.

---

# Checklist for a script others will run

- [ ] `--help` explains every argument
- [ ] Runs from any folder (absolute paths or `__file__`)
- [ ] Arguments for anything that changes between runs
- [ ] Logs to a file, with timestamps
- [ ] Returns non-zero on failure
- [ ] `--dry-run` if it changes or deletes things
- [ ] Has its own venv and `requirements.txt`

---

# Exercise D

Folder: `exercises/opt-d-cli-scripts/`

| File | Task |
|---|---|
| `stale_accounts.py` | Turn the stale accounts report into a proper command-line tool |

**Suggested time: 45 minutes**
