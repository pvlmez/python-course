---
marp: true
theme: default
paginate: true
header: "Python for IT Automation"
footer: "07 Functions"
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

# Module 07
## Functions

Name a piece of work, then reuse it

---

# In this module

- Defining and calling functions
- Parameters, arguments, defaults, keyword arguments
- `return`: one value, several values, or `None`
- `print` versus `return`
- Scope: where names live
- The call stack
- Docstrings and type hints
- `*args`, `**kwargs`, keyword-only parameters
- The mutable default trap
- Functions as values; `lambda`
- Worked examples: building a helper toolkit

---

# Why functions?

- **Reuse**: write it once, call it from many places
- **Names**: `disk_status(free)` says what happens; 8 lines of `if` don't
- **Testing**: check a small piece on its own
- **Change in one place**: fix a bug once

> If you copy and paste a block of code a second time, make it a function.

---

# Anatomy of a function

![w:1000](img/function-anatomy.svg)

---

# Defining and calling

```python
def greet(name):
    print(f"Hello {name}")

greet("Sam")          # Hello Sam
greet("Priya")        # Hello Priya
```

- `def` creates the function; nothing inside runs yet
- **Calling** it with `()` runs the body
- `name` is a **parameter**; `"Sam"` is the **argument** passed in
- The function must be defined **before** the line that calls it runs

---

# return sends a value back

```python
def bytes_to_gb(num_bytes):
    return num_bytes / 1024 ** 3

size = bytes_to_gb(5_368_709_120)     # 5.0
print(f"{bytes_to_gb(2 ** 31):.1f} GB")
```

- `return` ends the function immediately
- The call is **replaced by** the returned value
- A function with no `return` (or a bare `return`) gives back `None`

---

# print vs return

```python
def add_print(a, b):
    print(a + b)          # shows it, gives back None

def add_return(a, b):
    return a + b          # gives it back, shows nothing

x = add_print(2, 3)       # prints 5
y = add_return(2, 3)      # prints nothing
print(x, y)               # None 5
```

**Return values; let the caller decide whether to print them.**
Functions that return are reusable; functions that print are not.

---

# Early return

```python
def disk_status(free_pct, warn=25, crit=10):
    if free_pct < crit:
        return "CRITICAL"
    if free_pct < warn:
        return "WARNING"
    return "OK"
```

Each `return` leaves the function, so no `elif` or `else` is needed.
Guard clauses at the top keep the main logic un-indented:

```python
def average(values):
    if not values:
        return None
    return sum(values) / len(values)
```

---

# Several parameters

```python
def transfer_minutes(size_gb, speed_mbit):
    bits = size_gb * 1024 ** 3 * 8
    return bits / (speed_mbit * 1_000_000) / 60

transfer_minutes(50, 100)                      # positional: order matters
transfer_minutes(size_gb=50, speed_mbit=100)   # keyword: order doesn't
transfer_minutes(50, speed_mbit=100)           # mix: positional first
```

Keyword arguments make calls self-explanatory. Use them for anything that isn't obvious.

---

# Default values

```python
def disk_status(free_pct, warn=25, crit=10):
    ...

disk_status(20)                  # 'WARNING'  uses warn=25, crit=10
disk_status(20, warn=15)         # 'OK'
disk_status(8, crit=5)           # 'WARNING'
```

- Parameters with defaults come **after** those without
- Defaults are for the **usual** case; callers override when needed

---

# Returning several values

```python
def min_max_avg(values):
    return min(values), max(values), sum(values) / len(values)

low, high, avg = min_max_avg([11, 13, 85, 42, 7])
print(f"min {low}, max {high}, avg {avg:.1f}")
```

It returns **one tuple**, which we unpack. For more than three values, return a dict instead so the caller can use names.

---

# Scope: where names live

![w:1000](img/scope-legb.svg)

---

# Local variables stay local

```python
def make_label(host):
    label = f"[{host}]"       # local to make_label
    return label

make_label("WEB01")
print(label)                  # NameError: label only existed inside
```

```python
THRESHOLD = 10                # global (module level)

def is_low(free):
    return free < THRESHOLD   # reading a global is fine
```

Pass data **in** through parameters and **out** through `return`.
Avoid changing globals from inside functions (`global` keyword): it makes code hard to follow.

---

# Arguments are references

```python
def add_tag(tags, new):
    tags.append(new)          # changes the caller's list

def add_tag_safe(tags, new):
    return tags + [new]       # returns a new list, caller's list untouched

mine = ["prod"]
add_tag(mine, "web")          # mine is now ['prod', 'web']
other = add_tag_safe(mine, "eu")
```

Reassigning a parameter (`tags = [...]`) never affects the caller. Calling a mutating method on it does.

---

# The call stack

![w:950](img/call-stack.svg)

---

# Docstrings

```python
def bytes_to_human(num_bytes):
    """Turn a byte count into text like '4.2 MB'.

    Uses 1024-based units (KB, MB, GB, TB).
    """
    ...
```

- The first statement in the body, in triple quotes
- Shown by `help(bytes_to_human)` and when hovering in VS Code
- First line: what it does, in one sentence

---

# Type hints

```python
def bytes_to_human(num_bytes: int) -> str:
    ...

def find_server(name: str, servers: list[dict]) -> dict | None:
    ...
```

- Optional documentation of what goes in and out
- Python does **not** check them at run time
- VS Code (Pylance) uses them for autocomplete and to warn you about mistakes

---

<!-- _class: compact -->

# Worked example: a helper toolkit

`examples/07-functions/toolkit.py`

```python
def bytes_to_human(num_bytes: float) -> str:
    """Turn a byte count into text like '4.2 MB'."""
    size = float(num_bytes)
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if size < 1024:
            return f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} PB"


def is_valid_ipv4(text: str) -> bool:
    """True if text looks like an IPv4 address such as '10.0.0.1'."""
    parts = text.split(".")
    if len(parts) != 4:
        return False
    return all(p.isdigit() and int(p) <= 255 for p in parts)
```

---

# Worked example: using the toolkit

```python
servers = [("PROD-WEB01", "10.30.2.227", 11_811_160_064),
           ("TEST-APP03", "10.10.6.300", 45_634_027_520)]

for host, ip, free_bytes in servers:
    ip_text = ip if is_valid_ipv4(ip) else "INVALID"
    print(f"{host:<12}{ip_text:<14}{bytes_to_human(free_bytes):>10}")
```

```text
PROD-WEB01  10.30.2.227      11.0 GB
TEST-APP03  INVALID          42.5 GB
```

Small functions with clear names make the main code read like a description.

---

# Testing functions with assert

```python
assert bytes_to_human(2048) == "2.0 KB"
assert is_valid_ipv4("10.0.0.1")
assert not is_valid_ipv4("256.1.1.1")
print("All tests passed")
```

- `assert condition` does nothing if it's true, raises `AssertionError` if false
- A few asserts under your functions catch mistakes early
- Bigger projects use a test framework such as `pytest`

---

# *args: any number of arguments

```python
def log(level, *messages):
    print(f"[{level}]", " ".join(str(m) for m in messages))

log("INFO", "Backup", "finished", "in", 42, "seconds")
# [INFO] Backup finished in 42 seconds
```

`*messages` collects the extra positional arguments into a **tuple**.

The same `*` **unpacks** a list into arguments:

```python
parts = ["Backup", "failed"]
log("ERROR", *parts)
```

---

# **kwargs and keyword-only parameters

```python
def make_server(hostname, **fields):
    return {"hostname": hostname, **fields}

make_server("WEB01", env="prod", ram_gb=64)
# {'hostname': 'WEB01', 'env': 'prod', 'ram_gb': 64}
```

`**fields` collects extra keyword arguments into a **dict**.

Parameters after a bare `*` **must** be given by keyword:

```python
def delete_old(folder, *, days, dry_run=True):
    ...

delete_old("C:/Temp", days=30)          # clear
delete_old("C:/Temp", 30)               # TypeError: forces clarity
```

---

# The mutable default trap

![w:950](img/mutable-default.svg)

Use `None` as the default, and create the list or dict inside the function.

---

# Functions are values

```python
def shout(text):
    return text.upper()

f = shout               # no (): the function itself, not a call
f("hello")              # 'HELLO'

handlers = {"upper": str.upper, "lower": str.lower, "title": str.title}
handlers["title"]("jane smith")      # 'Jane Smith'
```

This is why `sorted(items, key=len)` works: you pass the function, `sorted` calls it.

---

# lambda: a small function in one expression

```python
by_ram = lambda s: s["ram_gb"]          # works, but use def for named functions

sorted(servers, key=lambda s: s["ram_gb"])     # this is where lambda shines
```

- `lambda params: expression`, with no `return` keyword
- Only one expression; no statements, no loops
- Use it for short `key=` functions; use `def` for everything else

---

# Designing good functions

- **One job.** If the name needs "and", split it.
- **Short.** Fits on a screen.
- **Good name.** A verb for actions (`write_report`), a noun or question for values (`disk_status`, `is_valid_ipv4`)
- **Inputs as parameters**, results as return values
- **No surprises**: don't change arguments or globals unless that's the point
- **Docstring** for anything not obvious

---

# Summary

- `def name(params):` defines; `name(args)` calls
- `return` sends a value back and ends the function; no return means `None`
- Positional, keyword and default arguments; keyword-only after `*`
- Local variables live inside the call; pass data in and return it out
- Docstrings, type hints and `assert` make functions easier to trust
- `*args` and `**kwargs` collect extra arguments
- Never use a mutable default; use `None`

---

# Exercise 07

Folder: `exercises/07-functions/`

| File | Task |
|---|---|
| `helpers.py` | Write `bytes_to_human`, `disk_status`, `is_valid_ipv4` (tests included) |
| `02_use_helpers.py` | Use your helpers to print a server report |
| `03_refactor.py` | Turn a long copy-pasted script into functions |
| `04_scope_puzzles.py` | Predict, run and explain five scope puzzles |
| `05_flexible_args.py` | Write a `make_report_line` with defaults and keyword-only options |

**Suggested time: 60 minutes**
