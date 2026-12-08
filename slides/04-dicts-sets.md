---
marp: true
theme: default
paginate: true
header: "Python for IT Automation"
footer: "04 Dictionaries and sets"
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

# Module 04
## Dictionaries and sets

Looking things up by name, and keeping things unique

---

# In this module

- Dictionaries: key → value
- Reading safely with `get`, changing, removing
- `keys()`, `values()`, `items()`
- Nested data: dicts in dicts, lists of dicts
- Dicts as lookup tables
- Counting with `Counter`
- Sets: unique values and set operations
- Worked examples: port lookup, reconciling two inventories

---

# Why dictionaries?

A list finds things by **position**. Often you want to find things by **name**.

```python
server = ["PROD-WEB01", "10.30.2.227", 64]
server[2]                 # is that RAM? disk? CPU?

server = {"hostname": "PROD-WEB01", "ip": "10.30.2.227", "ram_gb": 64}
server["ram_gb"]          # obvious
```

---

# A dictionary maps keys to values

![w:950](img/dict-structure.svg)

---

# Creating dictionaries

```python
server = {
    "hostname": "PROD-WEB01",
    "ip": "10.30.2.227",
    "ram_gb": 64,
}

empty = {}
same = dict(hostname="PROD-WEB01", ip="10.30.2.227")   # keyword form
pairs = dict([("http", 80), ("https", 443)])          # from (key, value) pairs
zipped = dict(zip(["http", "https"], [80, 443]))     # from two lists
```

- Keys are usually strings, but any **immutable** value works: numbers, tuples
- Values can be anything, including lists and other dicts
- A trailing comma after the last item is fine and makes edits easier

---

# Reading values

```python
>>> server["hostname"]
'PROD-WEB01'
>>> server["location"]
KeyError: 'location'
>>> server.get("location")              # None instead of an error
>>> server.get("location", "unknown")   # or a default you choose
'unknown'
>>> "ip" in server                      # checks KEYS, not values
True
>>> len(server)                         # number of keys
3
```

Use `[key]` when the key **must** be there; `.get(key, default)` when it might not be.

---

# Changing a dictionary

```python
server["ram_gb"] = 128          # update an existing key
server["owner"] = "Web team"    # add a new key (same syntax)

server.update({"os": "Windows Server 2022", "ram_gb": 256})   # several at once

removed = server.pop("owner")   # remove and return the value
del server["os"]                # remove, no return
server.pop("missing", None)     # no error if the key isn't there
```

Keys are **unique**: assigning to an existing key replaces its value.

---

# keys, values, items

```python
>>> server = {"hostname": "PROD-WEB01", "ip": "10.30.2.227", "ram_gb": 64}
>>> list(server.keys())
['hostname', 'ip', 'ram_gb']
>>> list(server.values())
['PROD-WEB01', '10.30.2.227', 64]
>>> list(server.items())
[('hostname', 'PROD-WEB01'), ('ip', '10.30.2.227'), ('ram_gb', 64)]
>>> sorted(server)                 # a dict gives its keys when used as a sequence
['hostname', 'ip', 'ram_gb']
```

Dicts remember **insertion order**. `items()` is what you'll loop over in module 05.

---

# setdefault: get it, or create it

```python
tags = {}
tags.setdefault("WEB01", []).append("prod")
tags.setdefault("WEB01", []).append("web")
tags.setdefault("DB02", []).append("prod")

print(tags)    # {'WEB01': ['prod', 'web'], 'DB02': ['prod']}
```

`setdefault(key, default)`: if the key is missing, store `default` first. Then return the value.

---

# Dictionaries as lookup tables

```python
PORT_NAMES = {
    22: "ssh",
    53: "dns",
    80: "http",
    443: "https",
    3389: "rdp",
}

port = 3389
print(f"Port {port} is {PORT_NAMES.get(port, 'unknown')}")
```

Lookups are **fast**: finding a key takes the same time whether the dict has 10 or 10 million entries.

---

# Worked example: port report

`examples/04-dicts-sets/port_lookup.py`

```python
PORT_NAMES = {22: "ssh", 53: "dns", 80: "http", 443: "https", 3389: "rdp"}
RISKY = {23: "telnet", 21: "ftp", 445: "smb"}

open_ports = [22, 443, 23, 8080]

known = {p: PORT_NAMES[p] for p in open_ports if p in PORT_NAMES}
risky = {p: RISKY[p] for p in open_ports if p in RISKY}

print("Known services:", known)
print("Risky services:", risky)
```

```text
Known services: {22: 'ssh', 443: 'https'}
Risky services: {23: 'telnet'}
```

(The `{... for ...}` is a dict comprehension: module 06. Read it as "for each port, if...".)

---

# Nested dictionaries

```python
config = {
    "smtp": {"host": "mail.example.com", "port": 587},
    "thresholds": {"warn_pct": 25, "crit_pct": 10},
    "admins": ["anna@example.com", "it-team@example.com"],
}

config["smtp"]["host"]              # 'mail.example.com'
config["thresholds"]["crit_pct"]    # 10
config["admins"][0]                 # 'anna@example.com'
config["smtp"]["port"] = 465
```

This is exactly the shape of JSON config files and web API responses.

---

# A list of dicts: many records

![w:950](img/list-of-dicts.svg)

---

# Records in practice

```python
servers = [
    {"hostname": "PROD-WEB01", "env": "prod", "ram_gb": 64},
    {"hostname": "TEST-APP03", "env": "test", "ram_gb": 8},
    {"hostname": "DEV-FS04",   "env": "dev",  "ram_gb": 16},
]

len(servers)                     # 3 records
servers[0]["hostname"]           # 'PROD-WEB01'
servers[-1]["ram_gb"] = 32       # change a field in the last record
servers.append({"hostname": "PROD-DB05", "env": "prod", "ram_gb": 128})
```

Reading a CSV file (optional module A) gives you exactly this structure.

---

# Counting with Counter

```python
from collections import Counter

envs = ["prod", "test", "prod", "dev", "prod", "test"]
counts = Counter(envs)

counts                    # Counter({'prod': 3, 'test': 2, 'dev': 1})
counts["prod"]            # 3
counts["staging"]         # 0: missing keys count as zero
counts.most_common(2)     # [('prod', 3), ('test', 2)]
```

A `Counter` is a dict whose values are counts. We'll build counts by hand with a loop in module 05.

---

# defaultdict: a dict with a default

```python
from collections import defaultdict

by_env = defaultdict(list)          # missing keys start as []
by_env["prod"].append("WEB01")
by_env["prod"].append("DB02")
by_env["test"].append("APP03")

dict(by_env)    # {'prod': ['WEB01', 'DB02'], 'test': ['APP03']}
```

Same result as `setdefault`, with less typing.

---

# Sets: unique values, no order

```python
envs = {"prod", "test", "prod", "dev"}
print(envs)                         # {'dev', 'prod', 'test'}  (order varies)

unique = set(["WEB01", "DB02", "WEB01"])    # remove duplicates from a list
len(unique)                          # 2

empty = set()                        # NOT {}: that's an empty dict!
envs.add("staging")
envs.discard("dev")                  # no error if missing
envs.remove("dev")                   # KeyError if missing
"prod" in envs                       # fast membership test
```

---

# Set operations

![w:1000](img/sets-venn.svg)

---

# Worked example: reconcile two inventories

`examples/04-dicts-sets/reconcile.py`

```python
cmdb = ["PROD-WEB01", "PROD-DB02", "TEST-APP03", "DEV-FS04", "PROD-WEB01"]
monitoring = ["PROD-WEB01", "PROD-DB02", "PROD-LB09"]

in_cmdb = set(cmdb)
monitored = set(monitoring)

print("Duplicates in CMDB:", len(cmdb) - len(in_cmdb))
print("Not monitored:     ", sorted(in_cmdb - monitored))
print("Unknown to CMDB:   ", sorted(monitored - in_cmdb))
print("All good:          ", sorted(in_cmdb & monitored))
```

```text
Duplicates in CMDB: 1
Not monitored:      ['DEV-FS04', 'TEST-APP03']
Unknown to CMDB:    ['PROD-LB09']
All good:           ['PROD-DB02', 'PROD-WEB01']
```

---

# Which collection when?

| Need | Use |
|---|---|
| Items in order, duplicates allowed, will change | `list` |
| A fixed record, positions have meaning | `tuple` |
| Look up a value by a key | `dict` |
| Unique values, fast "is it in there?", compare groups | `set` |
| Count how often things occur | `Counter` |
| Group things under a key | `defaultdict(list)` or `setdefault` |

---

# Common mistakes

| Mistake | Result | Fix |
|---|---|---|
| `d["missing"]` | `KeyError` | `d.get("missing", default)` |
| `{}` for an empty set | you get a dict | `set()` |
| `"value" in d` | checks keys, not values | `"value" in d.values()` |
| list as a dict key | `TypeError: unhashable` | use a tuple |
| expecting set order | order is arbitrary | `sorted(my_set)` |

---

# Summary

- A dict maps unique keys to values; look up with `d[key]` or `d.get(key, default)`
- Add or update with `d[key] = value`; remove with `pop` or `del`
- `keys()`, `values()`, `items()`
- Nest dicts and lists to model real data; a list of dicts holds records
- `Counter` counts; `defaultdict(list)` groups
- Sets hold unique values; `&`, `|`, `-`, `^` compare groups

---

# Exercise 04

Folder: `exercises/04-dicts-sets/`

| File | Task |
|---|---|
| `01_server_dict.py` | Read, update, add and remove fields of one server |
| `02_lookups.py` | Port names and department owners as lookup tables |
| `03_nested_config.py` | Navigate and change a nested configuration |
| `04_counting.py` | Count operating systems and statuses with Counter |
| `05_reconcile.py` | Compare three server lists with sets |

**Suggested time: 50 minutes**
