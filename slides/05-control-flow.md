---
marp: true
theme: default
paginate: true
header: "Python for IT Automation"
footer: "05 Control flow"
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

# Module 05
## Control flow

Making decisions and repeating work

---

# In this module

- `if`, `elif`, `else`, and conditional expressions
- Truthiness
- `match` (pattern matching), briefly
- `for` loops over lists, strings, dicts, ranges
- `enumerate` and `zip`
- Loop patterns: total, count, collect, find, group
- `break`, `continue`, and loop `else`
- `while` loops
- Nested loops

---

# if / elif / else

![w:1000](img/if-elif-flow.svg)

---

# if rules

```python
if free_pct < 10:
    status = "CRITICAL"
elif free_pct < 25:
    status = "WARNING"
else:
    status = "OK"
```

- Each test ends with `:`, the body is indented
- `elif` and `else` are optional; use as many `elif` as you need
- Python checks top to bottom and runs **only the first** true branch
- Order matters: put the most specific test first

---

# A classic bug: if instead of elif

```python
free_pct = 4

if free_pct < 10:
    status = "CRITICAL"
if free_pct < 25:            # also true for 4!
    status = "WARNING"

print(status)                # WARNING   (wrong)
```

Two separate `if`s are two separate decisions. Use `elif` when only one branch should win.

---

# Combining conditions

```python
if env == "prod" and free_pct < 10:
    page_on_call()

if os_name.startswith("Windows") or os_name.startswith("Win"):
    ...

if not is_enabled:
    ...

if 9 <= hour < 17:              # chained comparison
    print("Business hours")

if env in ("prod", "staging"):  # one of several values
    ...
```

---

# Nested ifs

```python
if env == "prod":
    if free_pct < 10:
        print("Page the on-call engineer")
    else:
        print("Prod is fine")
else:
    print("Not production, no page")
```

More than two levels deep is hard to read. Often `and`, `elif` or an early `continue` (later) flattens it.

---

# Truthiness

![w:950](img/truthiness.svg)

```python
if servers:                 # "if the list is not empty"
    print(f"{len(servers)} servers to check")

if not name.strip():        # "if the name is blank"
    print("Name is required")
```

To test for `None` specifically, use `is None`: `0` and `""` are falsy too.

---

# Conditional expressions

A one-line `if/else` that produces a **value**:

```python
status = "LOW" if free_pct < 10 else "OK"

label = f"{count} server{'s' if count != 1 else ''}"

print("UP" if is_up else "DOWN")
```

Read it as: *value_if_true* **if** *condition* **else** *value_if_false*.
Good for short choices. Use a full `if` block for anything longer.

---

# match: choosing by value (Python 3.10+)

```python
match command:
    case "start":
        print("Starting service")
    case "stop" | "halt":
        print("Stopping service")
    case "restart":
        print("Restarting service")
    case _:
        print(f"Unknown command: {command}")
```

- `|` means "or"; `_` matches anything (the default)
- An `if/elif` chain does the same job. Use whichever reads better.

---

# for loops: do something for each item

![w:1000](img/for-loop-flow.svg)

---

# Looping over things

```python
for srv in ["WEB01", "DB02", "APP03"]:      # a list
    print("Checking", srv)

for ch in "WEB01":                           # a string: each character
    print(ch)

for port in {22, 80, 443}:                   # a set (any order)
    print(port)

for key in server:                           # a dict: its keys
    print(key, "=", server[key])

for key, value in server.items():            # a dict: keys AND values
    print(f"{key}: {value}")
```

The loop variable (`srv`, `ch`, `key`) is a normal variable. Pick a meaningful name.

---

# range: counting loops

```python
for i in range(3):              # 0, 1, 2
    print("Attempt", i + 1)

for n in range(1, 11):          # 1 to 10
    print(n, n ** 2)

for port in range(8000, 8010):
    print(f"Would scan port {port}")
```

Don't use `range(len(lst))` to get items. Loop over the list directly, or use `enumerate`.

---

# enumerate: position and value

```python
servers = ["WEB01", "DB02", "APP03"]

for i, srv in enumerate(servers):
    print(i, srv)                 # 0 WEB01, 1 DB02, 2 APP03

for number, srv in enumerate(servers, start=1):
    print(f"{number}. {srv}")     # 1. WEB01 ...
```

---

# zip: walk several lists together

```python
hosts = ["WEB01", "DB02", "APP03"]
ips = ["10.0.0.1", "10.0.0.2", "10.0.0.3"]
owners = ["web", "dba", "apps"]

for host, ip, owner in zip(hosts, ips, owners):
    print(f"{host:<6} {ip:<10} {owner}")
```

`zip` stops at the shortest list. `dict(zip(hosts, ips))` builds a lookup table.

---

# Loop pattern 1: total

```python
servers = [
    {"hostname": "PROD-WEB01", "env": "prod", "ram_gb": 64, "disk_free_pct": 11},
    {"hostname": "PROD-FS02", "env": "prod", "ram_gb": 64, "disk_free_pct": 4},
    {"hostname": "TEST-APP03", "env": "test", "ram_gb": 8, "disk_free_pct": 85},
    {"hostname": "DEV-APP04", "env": "dev", "ram_gb": 4, "disk_free_pct": 71},
]

total_ram = 0                        # 1. start value
for srv in servers:
    total_ram += srv["ram_gb"]       # 2. update in the loop
print(total_ram)                     # 3. use after the loop: 140
```

(For a plain list of numbers, `sum()` does this for you.)

---

# Loop pattern 2: count and collect

```python
low_disk = []                        # collect matching items
prod_count = 0                       # count matching items

for srv in servers:
    if srv["disk_free_pct"] < 15:
        low_disk.append(srv["hostname"])
    if srv["env"] == "prod":
        prod_count += 1

print(low_disk)                      # ['PROD-WEB01', 'PROD-FS02']
print(prod_count)                    # 2
```

---

# Loop pattern 3: best so far

```python
largest = None
for srv in servers:
    if largest is None or srv["ram_gb"] > largest["ram_gb"]:
        largest = srv

print(largest["hostname"])          # PROD-WEB01 (first of the two 64 GB servers)
```

Shortcut once you know it (module 06):
`max(servers, key=lambda s: s["ram_gb"])`

---

# Loop pattern 4: count per group

![w:900](img/counting-pattern.svg)

```python
counts = {}
for srv in servers:
    env = srv["env"]
    counts[env] = counts.get(env, 0) + 1
```

---

# Loop pattern 5: list per group

```python
by_env = {}
for srv in servers:
    by_env.setdefault(srv["env"], []).append(srv["hostname"])

for env, hosts in sorted(by_env.items()):
    print(f"{env}: {', '.join(hosts)}")
```

```text
dev: DEV-APP04
prod: PROD-WEB01, PROD-FS02
test: TEST-APP03
```

---

<!-- _class: compact -->

# Worked example: disk status report

`examples/05-control-flow/disk_status.py`

```python
WARN, CRIT = 25, 10
counts = {"OK": 0, "WARNING": 0, "CRITICAL": 0}

for srv in servers:
    free = srv["disk_free_pct"]
    if free < CRIT:
        status = "CRITICAL"
    elif free < WARN:
        status = "WARNING"
    else:
        status = "OK"
    counts[status] += 1
    print(f"{srv['hostname']:<12} {free:>3}%  {status}")

print(counts)
```

Note `srv['hostname']` uses single quotes inside the double-quoted f-string.

---

# break and continue

```python
for line in lines:
    if line.startswith("#"):
        continue                 # skip the rest of this pass, go to the next item
    if line == "END":
        break                    # leave the loop completely
    print(line)
```

- `continue` is good for "skip the ones we don't care about" at the top of a loop
- `break` is good for "stop as soon as we've found it"

---

# Finding the first match

```python
target = None
for srv in servers:
    if srv["disk_free_pct"] < 5:
        target = srv
        break                    # no need to keep looking

if target is None:
    print("No server below 5%")
else:
    print("First critical server:", target["hostname"])
```

---

# for ... else

The `else` of a loop runs **only if the loop did not `break`**.

```python
for srv in servers:
    if srv["env"] == "staging":
        print("Found a staging server:", srv["hostname"])
        break
else:
    print("No staging servers")
```

Useful for searches. It surprises many people, so add a comment when you use it.

---

# while loops

![w:950](img/while-loop-flow.svg)

---

# When to use while

`for`: you know what to loop over. `while`: you loop **until something happens**.

```python
# keep asking until the answer is valid
answer = ""
while answer not in ("y", "n"):
    answer = input("Continue? [y/n] ").strip().lower()
```

```python
# the "loop and a half": decide in the middle
while True:
    name = input("Server name (blank to stop): ").strip()
    if not name:
        break
    print("Added", name)
```

A loop that never ends: press **Ctrl+C** to stop the script.

---

# Worked example: retry with a limit

`examples/05-control-flow/retry.py`

```python
import random
import time

MAX_ATTEMPTS = 5
attempt = 0
connected = False

while attempt < MAX_ATTEMPTS and not connected:
    attempt += 1
    print(f"Attempt {attempt}...")
    connected = random.random() < 0.3     # pretend: 30% chance it works
    if not connected:
        time.sleep(0.5 * attempt)          # wait a bit longer each time

print("Connected!" if connected else f"Gave up after {attempt} attempts")
```

---

# Nested loops

```python
racks = {"A": ["WEB01", "WEB02"], "B": ["DB01"], "C": ["FS01", "FS02", "FS03"]}

for rack, hosts in racks.items():
    for host in hosts:
        print(f"rack {rack}: {host}")
```

- The inner loop runs completely for **each** pass of the outer loop
- `break` only leaves the **innermost** loop
- 1,000 × 1,000 items is a million passes: watch out with big data

---

# Don't change a list while looping over it

```python
servers = ["WEB01", "TEST01", "TEST02", "DB02"]
for s in servers:
    if s.startswith("TEST"):
        servers.remove(s)        # skips items!

print(servers)                   # ['WEB01', 'TEST02', 'DB02']
```

Build a new list instead:

```python
keep = []
for s in servers:
    if not s.startswith("TEST"):
        keep.append(s)
servers = keep
```

---

# Summary

- `if / elif / else`: only the first true branch runs
- Empty and zero values are falsy; use `is None` for None
- `for` loops over anything iterable; `range`, `enumerate`, `zip` help
- Patterns: total, count, collect, best-so-far, count per group, list per group
- `break` leaves, `continue` skips, loop `else` runs if no `break`
- `while` for "until something happens"; always have a way out

---

# Exercise 05

Folder: `exercises/05-control-flow/`

| File | Task |
|---|---|
| `01_disk_status.py` | Classify servers and count each status |
| `02_group_by_env.py` | Count, sum and list hostnames per environment |
| `03_find_first.py` | Find the first match with `break`, report if none |
| `04_password_check.py` | Keep asking until a password meets the policy |
| `05_menu.py` | A small text menu with `while` and `match` |
| `06_patch_window.py` | Nested loops: build a patch schedule for racks and nights |

**Suggested time: 60 minutes**
