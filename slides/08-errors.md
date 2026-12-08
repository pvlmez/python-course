---
marp: true
theme: default
paginate: true
header: "Python for IT Automation"
footer: "08 Errors and debugging"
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

# Module 08
## Errors and debugging

Reading errors, handling them, and finding bugs

---

# In this module

- Three kinds of problems: syntax errors, exceptions, logic errors
- Reading a traceback
- Common exceptions and what causes them
- `try`, `except`, `else`, `finally`
- The exception hierarchy
- Raising your own exceptions
- "Ask forgiveness" versus "look before you leap"
- Debugging: `print`, the VS Code debugger, `breakpoint()`

---

# Three kinds of problems

| Kind | When | Example | Python tells you? |
|---|---|---|---|
| **Syntax error** | before anything runs | missing `:` or `)` | Yes, nothing runs |
| **Exception** | while running | `int("abc")` | Yes, script stops there |
| **Logic error** | while running | `<` instead of `>` | **No.** Wrong output |

Syntax errors and exceptions are the *easy* ones: Python points at them.
Logic errors need tests and debugging.

---

# Syntax errors

```python
def status(free_pct)
    return "OK"
```

```text
  File "C:\course\check.py", line 1
    def status(free_pct)
                        ^
SyntaxError: expected ':'
```

- Nothing in the file runs
- The `^` marks where Python got confused; the real mistake is often just **before** it
- VS Code underlines most of these in red as you type

---

# Reading a traceback

![w:1000](img/traceback-reading.svg)

---

# The traceback, step by step

1. **Last line**: the exception type and message. `KeyError: 'ram'`
2. **The last `File ... line N` entry**: where it happened. Line 7, in `summary`
3. **The lines above**: how we got there. Line 12 called `summary`
4. Click the file path in the VS Code terminal to jump to the line

Then ask: *what value did I expect here, and what did I actually have?*

---

# Common exceptions

| Exception | Typical cause |
|---|---|
| `NameError` | Typo in a name, or used before assigning |
| `TypeError` | Wrong type: `"Disk " + 80`, `len(5)`, wrong number of arguments |
| `ValueError` | Right type, bad value: `int("abc")` |
| `KeyError` | Missing dict key |
| `IndexError` | List index past the end |
| `AttributeError` | Method doesn't exist: `None.upper()`, `[].lower()` |
| `ZeroDivisionError` | Dividing by zero |
| `FileNotFoundError` | Opening a file that isn't there |
| `PermissionError` | No rights, or the file is open in another program |
| `ModuleNotFoundError` | Typo in an import, or package not installed |

---

# AttributeError on None

The most confusing one for beginners:

```python
servers = ["WEB01", "DB02"]
servers = servers.sort()          # sort() returns None
print(servers.upper())
```

```text
AttributeError: 'NoneType' object has no attribute 'upper'
```

"`'NoneType' object has no attribute...`" means: **a variable you thought held something holds `None`**. Find where it was assigned.

---

# Handling exceptions: try / except

```python
text = input("Disk size in GB: ")
try:
    size = int(text)
except ValueError:
    print(f"'{text}' is not a whole number")
    size = None
```

- Code in `try` runs normally
- If a `ValueError` happens, Python jumps to the `except` block
- Afterwards, the script **carries on**
- Any other exception still stops the script

---

# The full shape

![w:1000](img/try-except-flow.svg)

---

# else and finally

```python
try:
    f = open("data/users.csv", encoding="utf-8")
except FileNotFoundError:
    print("users.csv is missing")
else:
    print("First line:", f.readline().strip())    # only if no exception
    f.close()
finally:
    print("Check complete")                       # always
```

- `else`: code that should run only if `try` worked. Keeps `try` small.
- `finally`: clean-up that must happen no matter what
- For files, `with` (module 10) does the clean-up for you

---

# Catching several exceptions

```python
try:
    value = int(row["ram_gb"])
except KeyError:
    print("Row has no ram_gb column")
except ValueError:
    print(f"Bad number: {row['ram_gb']!r}")

try:
    value = int(row["ram_gb"])
except (KeyError, ValueError) as e:       # same handling for both
    print(f"Skipping row: {e!r}")
```

`as e` gives you the exception object: `str(e)` is the message, `type(e).__name__` the type.

---

# The exception hierarchy

![w:1000](img/exception-hierarchy.svg)

---

# Catch specific exceptions

```python
try:
    process(row)
except:                  # bare except: catches EVERYTHING, even Ctrl+C
    pass                 # and hides the problem
```

This turns real bugs into silence. Instead:

- Catch the **specific** exception you expect and know how to handle
- If you must catch broadly, use `except Exception as e:` and **report** it
- Keep the `try` block as **small** as possible

---

<!-- _class: compact -->

# Worked example: safe number input

`examples/08-errors/safe_input.py`

```python
def ask_int(prompt, minimum=None, maximum=None):
    """Keep asking until the user types a whole number in range."""
    while True:
        text = input(prompt)
        try:
            value = int(text)
        except ValueError:
            print(f"  '{text}' is not a whole number.")
            continue
        if minimum is not None and value < minimum:
            print(f"  Must be at least {minimum}.")
        elif maximum is not None and value > maximum:
            print(f"  Must be at most {maximum}.")
        else:
            return value

days = ask_int("Days of logs to keep (1-365): ", 1, 365)
```

---

<!-- _class: compact -->

# Worked example: skip bad records, don't crash

`examples/08-errors/skip_bad_rows.py`

```python
rows = ["WEB01,64", "DB02,128", "APP03,lots", "FS04", "LB05,8"]

total_ram, problems = 0, []
for line_no, line in enumerate(rows, start=1):
    try:
        host, ram = line.split(",")
        total_ram += int(ram)
    except ValueError as e:
        problems.append(f"line {line_no}: {line!r} ({e})")

print("Total RAM:", total_ram)
print(f"{len(problems)} bad line(s):")
for p in problems:
    print("  ", p)
```

```text
Total RAM: 200
2 bad line(s):
   line 3: 'APP03,lots' (invalid literal for int() with base 10: 'lots')
   line 4: 'FS04' (not enough values to unpack (expected 2, got 1))
```

---

# Raising exceptions

Your own functions can refuse bad input:

```python
def disk_status(free_pct, warn=25, crit=10):
    if not 0 <= free_pct <= 100:
        raise ValueError(f"free_pct must be 0-100, got {free_pct}")
    ...
```

- Raise early, with a message that says what was wrong **and** what was expected
- Pick a fitting built-in type: `ValueError`, `TypeError`, `FileNotFoundError`...
- Re-raise after logging with a bare `raise` inside `except`

---

# Custom exceptions

```python
class ConfigError(Exception):
    """The configuration file is missing a required setting."""

def load_threshold(config):
    if "crit_pct" not in config:
        raise ConfigError("crit_pct is missing from the config")
    return config["crit_pct"]

try:
    crit = load_threshold({})
except ConfigError as e:
    print("Config problem:", e)
```

Two lines of code give callers a precise thing to catch.

---

# Two styles

**Look before you leap (LBYL):** check first

```python
if "ram_gb" in server and server["ram_gb"].isdigit():
    ram = int(server["ram_gb"])
```

**Easier to ask forgiveness (EAFP):** try it, handle failure

```python
try:
    ram = int(server["ram_gb"])
except (KeyError, ValueError):
    ram = None
```

Python code often prefers EAFP: it's shorter and handles cases you didn't think of (`" 64"`, `"-1"`). Use whichever is clearer.

---

# assert: catch your own mistakes

```python
def average(values):
    assert len(values) > 0, "average() needs at least one value"
    return sum(values) / len(values)
```

- For things that should **never** happen if your code is correct
- Not for validating user input or files: use `if` and `raise` for those
- Asserts can be switched off (`python -O`), so don't rely on them for safety

---

# Debugging with print

```python
for srv in servers:
    print(f"DEBUG {srv=}")              # the = shows the name and the value
    total += srv["ram_gb"]
```

- Print the values **just before** the line that fails
- `print(repr(value))` or `{value!r}` shows quotes and hidden spaces: `'WEB01 '`
- `print(type(value))` when you're not sure what you have
- Remove debug prints when done (or use logging: optional module D)

---

# The VS Code debugger

![w:1000](img/debugger.svg)

---

# Using the debugger

1. Click left of a line number to set a **breakpoint** (red dot), or press **F9**
2. Press **F5** and choose *Python File*
3. The script pauses at the breakpoint. Look at the **Variables** panel.
4. **F10** runs the next line; **F11** steps into a function call; **F5** continues
5. Hover over any variable to see its value
6. The **Debug Console** lets you type expressions while paused

You can also pause from code with `breakpoint()`.

---

# Logic errors: a method

1. **Reproduce** it with the smallest input you can
2. **Predict** what each line should produce
3. **Observe** what it actually produces (print or debugger)
4. The first place where prediction and reality differ is your bug
5. Fix it, then re-run the original case

Explaining the code line by line to someone else (or a rubber duck) finds many bugs on its own.

---

# Summary

- Syntax errors stop everything; exceptions stop at a line; logic errors stay silent
- Read tracebacks bottom up: what, where, how we got there
- `try` / `except SpecificError` / `else` / `finally`; keep `try` small
- Never use a bare `except:`; catch what you can handle
- `raise ValueError("clear message")` to reject bad input
- Debug with `print(f"{x=}")`, breakpoints and stepping

---

# Exercise 08

Folder: `exercises/08-errors/`

| File | Task |
|---|---|
| `01_fix_me.py` | Six bugs: fix them one at a time by reading the errors |
| `02_read_tracebacks.md` | Five tracebacks: say what went wrong and where |
| `03_safe_input.py` | `ask_int` and `ask_yes_no` with `try` / `except` |
| `04_parse_records.py` | Parse messy records, skip and report bad ones |
| `05_validate.py` | Raise clear exceptions from a validation function |
| `06_debugger.py` | Find a logic bug with the VS Code debugger |

**Suggested time: 60 minutes**
