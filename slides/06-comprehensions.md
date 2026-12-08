---
marp: true
theme: default
paginate: true
header: "Python for IT Automation"
footer: "06 Comprehensions and iteration"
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

# Module 06
## Comprehensions and iteration

Building, filtering and sorting collections concisely

---

# In this module

- Iterables: what you can loop over
- List comprehensions: transform and filter
- Dict and set comprehensions
- Generator expressions with `sum`, `any`, `all`, `max`
- Sorting with `key=` and `lambda`
- `min` and `max` with `key=`
- When **not** to use a comprehension

---

# Iterables

![w:950](img/iterables.svg)

---

# The pattern we keep writing

```python
names = []
for srv in servers:
    if srv["env"] == "prod":
        names.append(srv["hostname"])
```

Start with an empty list, loop, maybe filter, append something.
It's so common that Python has a shorter form.

---

# List comprehensions

![w:1000](img/comprehension-anatomy.svg)

---

# Transform every item

```python
>>> hosts = ["web01", "db02", "app03"]
>>> [h.upper() for h in hosts]
['WEB01', 'DB02', 'APP03']

>>> sizes_mb = [512, 2048, 128]
>>> [mb / 1024 for mb in sizes_mb]
[0.5, 2.0, 0.125]

>>> [f"{h}.corp.example.com" for h in hosts]
['web01.corp.example.com', 'db02.corp.example.com', 'app03.corp.example.com']

>>> [len(h) for h in hosts]
[5, 4, 5]
```

---

# Filter items

```python
>>> disk_free = [11, 4, 85, 71, 23, 9]
>>> [d for d in disk_free if d < 10]
[4, 9]

>>> hosts = ["PROD-WEB01", "TEST-APP03", "PROD-DB02"]
>>> [h for h in hosts if h.startswith("PROD")]
['PROD-WEB01', 'PROD-DB02']

>>> lines = ["# comment", "server=WEB01", "", "port=443"]
>>> [line for line in lines if line and not line.startswith("#")]
['server=WEB01', 'port=443']
```

---

# Transform and filter

```python
>>> [srv["hostname"] for srv in servers if srv["disk_free_pct"] < 15]
['PROD-WEB01', 'PROD-FS02']

>>> raw = "  WEB01 , db02,, App03  "
>>> [part.strip().upper() for part in raw.split(",") if part.strip()]
['WEB01', 'DB02', 'APP03']
```

The second one is a very common clean-up line: split, strip, drop blanks, normalise.

---

# if/else inside a comprehension

A condition **after** `for` filters. A conditional expression **before** `for` chooses a value.

```python
>>> free = [11, 4, 85]
>>> ["LOW" if f < 10 else "OK" for f in free]       # every item, two possible values
['OK', 'LOW', 'OK']

>>> [f for f in free if f < 10]                      # only some items
[4]
```

---

# Dict comprehensions

`{key: value for item in iterable}`

```python
>>> {srv["hostname"]: srv["ip"] for srv in servers}
{'PROD-WEB01': '10.30.2.227', 'PROD-FS02': '10.10.4.158', ...}

>>> ports = {"http": 80, "https": 443, "rdp": 3389}
>>> {port: name for name, port in ports.items()}     # flip keys and values
{80: 'http', 443: 'https', 3389: 'rdp'}

>>> {name: port for name, port in ports.items() if port < 1024}
{'http': 80, 'https': 443}
```

---

# Set comprehensions

`{expression for item in iterable}`, no colon:

```python
>>> {srv["env"] for srv in servers}
{'prod', 'test', 'dev'}

>>> emails = ["Anna@Example.com", "anna@example.com", "ben@example.com"]
>>> {e.lower() for e in emails}
{'anna@example.com', 'ben@example.com'}
```

---

# Nested comprehensions

```python
racks = [["WEB01", "WEB02"], ["DB01"], ["FS01", "FS02"]]

all_hosts = [host for rack in racks for host in rack]
# ['WEB01', 'WEB02', 'DB01', 'FS01', 'FS02']
```

Read the `for` parts left to right, like nested loops:

```python
for rack in racks:
    for host in rack:
        all_hosts.append(host)
```

One level of nesting is fine. More than that: write the loops.

---

# Generator expressions

Same syntax with `()` instead of `[]`: values are produced one at a time, no list is built.

```python
total_ram = sum(srv["ram_gb"] for srv in servers)

any_critical = any(srv["disk_free_pct"] < 10 for srv in servers)

all_named = all(srv["hostname"] for srv in servers)

longest = max(len(h) for h in hosts)
```

When it's the only argument to a function, you don't need extra parentheses.

---

# any() and all()

```python
>>> any([False, True, False])         # at least one True
True
>>> all([True, True, False])          # every one True
False
>>> any([])                           # nothing is True
False
>>> all([])                           # nothing is False!
True
```

```python
password = "Correct-Horse-42"
ok = (len(password) >= 12
      and any(c.isupper() for c in password)
      and any(c.isdigit() for c in password))
```

---

# Sorting by a key

![w:950](img/sorted-key.svg)

---

# key= and lambda

`key=` takes a **function** that is called on every item. Items are sorted by what it returns.

```python
sorted(hosts, key=len)                          # by length
sorted(hosts, key=str.lower)                    # case-insensitive

sorted(servers, key=lambda s: s["ram_gb"])      # by a dict field
sorted(servers, key=lambda s: s["ram_gb"], reverse=True)[:3]   # top 3
```

`lambda s: s["ram_gb"]` is a tiny unnamed function: "given `s`, return `s["ram_gb"]`".
It's the same as:

```python
def ram(s):
    return s["ram_gb"]
```

---

# Sorting by several things

Return a **tuple**: Python compares the first item, then the second on a tie.

```python
sorted(servers, key=lambda s: (s["env"], s["hostname"]))
# dev servers A to Z, then prod A to Z, then test A to Z

sorted(servers, key=lambda s: (s["env"], -s["ram_gb"]))
# by env, and within an env the most RAM first (the minus flips numbers)
```

---

# min and max with key

```python
>>> max(servers, key=lambda s: s["ram_gb"])
{'hostname': 'PROD-WEB01', 'env': 'prod', 'ram_gb': 64, ...}

>>> min(servers, key=lambda s: s["disk_free_pct"])["hostname"]
'PROD-FS02'

>>> max(hosts, key=len)
'web01'
```

They return the whole **item**, not the key value.
On an empty list they raise `ValueError`; pass `default=None` to avoid it.

---

# Worked example: one-liners for a server list

`examples/06-comprehensions/server_queries.py`

```python
prod = [s for s in servers if s["env"] == "prod"]
ip_of = {s["hostname"]: s["ip"] for s in servers}
envs = sorted({s["env"] for s in servers})
total_ram = sum(s["ram_gb"] for s in prod)
top3 = sorted(servers, key=lambda s: s["ram_gb"], reverse=True)[:3]
needs_patch = any(s["last_patched"] < "2026-09-01" for s in servers)

print(f"{len(prod)} prod servers with {total_ram} GB RAM in total")
print("Environments:", ", ".join(envs))
print("IP of PROD-WEB01:", ip_of["PROD-WEB01"])
print("Biggest:", [s["hostname"] for s in top3])
print("Anything unpatched since September?", needs_patch)
```

---

# When not to use a comprehension

- When you need `print`, logging, or other side effects in the loop
- When the logic needs more than one `if` or an `elif`
- When it no longer fits on one or two lines
- When you need `break`

```python
# too clever
r = [x["h"] for x in d if x["e"] == "prod" and (x["f"] < 10 or x["r"] < 8) and x["h"][:2] != "DC"]
```

**Readable beats short.** A plain loop is never wrong.

---

# Summary

- Comprehensions: `[expr for x in items if cond]`, also `{k: v ...}` and `{x ...}`
- A filter goes after `for`; a choice (`a if c else b`) goes before it
- Generator expressions feed `sum`, `any`, `all`, `min`, `max` without building a list
- `sorted(items, key=...)`; a tuple key sorts by several fields
- `min`/`max` with `key=` return the whole item

---

# Exercise 06

Folder: `exercises/06-comprehensions/`

| File | Task |
|---|---|
| `01_rewrite_loops.py` | Rewrite five loops as comprehensions |
| `02_clean_list.py` | Clean a messy comma-separated list in one expression |
| `03_lookup_dicts.py` | Build lookup dicts with dict comprehensions |
| `04_sorting.py` | Sort servers by one and by several keys; top N |
| `05_checks.py` | Health checks with `any`, `all`, `min`, `max` |

**Suggested time: 45 minutes**
