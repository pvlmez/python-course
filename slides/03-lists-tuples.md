---
marp: true
theme: default
paginate: true
header: "Python for IT Automation"
footer: "03 Lists and tuples"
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

# Module 03
## Lists and tuples

Keeping many values in order

---

# In this module

- Creating lists; indexing and slicing
- Changing lists: add, remove, replace, sort
- Functions that work on lists: `len`, `sum`, `min`, `max`, `sorted`
- **References and copies**: the big gotcha
- Nested lists
- Unpacking
- Tuples: fixed records
- Worked examples: a maintenance list, largest files, parsing text into lists

---

# Why lists?

One variable per value doesn't scale:

```python
server1 = "PROD-WEB01"
server2 = "PROD-DB02"
server3 = "TEST-APP03"
# ... 500 more?
```

A **list** holds any number of values, in order, under one name:

```python
servers = ["PROD-WEB01", "PROD-DB02", "TEST-APP03"]
```

---

# Creating lists

```python
servers = ["WEB01", "DB02", "APP03", "FS04"]
disk_free = [11, 13, 85, 42, 7]
mixed = ["WEB01", 443, True, None]       # allowed, but rarely a good idea
empty = []

from_text = "WEB01,DB02,APP03".split(",")    # ['WEB01', 'DB02', 'APP03']
from_range = list(range(1, 6))               # [1, 2, 3, 4, 5]
from_string = list("abc")                    # ['a', 'b', 'c']
```

Keep one kind of thing per list.

---

# Indexing and slicing

![w:1000](img/list-indexing.svg)

Exactly the same rules as strings: start at 0, negative from the end, slices stop before `stop`.

---

# Lists are mutable

Unlike strings, lists can be changed in place.

```python
>>> servers = ["WEB01", "DB02", "APP03"]
>>> servers[1] = "DB02-NEW"          # replace one item
>>> servers
['WEB01', 'DB02-NEW', 'APP03']
>>> servers[0:2] = ["A", "B", "C"]   # replace a slice (sizes may differ)
>>> servers
['A', 'B', 'C', 'APP03']
```

---

# Adding items

```python
servers = ["WEB01", "DB02"]

servers.append("APP03")              # one item at the end
# ['WEB01', 'DB02', 'APP03']

servers.extend(["FS04", "LB05"])     # every item from another list
# ['WEB01', 'DB02', 'APP03', 'FS04', 'LB05']

servers.insert(0, "DC00")            # at a position
# ['DC00', 'WEB01', 'DB02', 'APP03', 'FS04', 'LB05']

both = servers + ["X", "Y"]          # + makes a NEW list
```

`append(["FS04", "LB05"])` would add **one** item: a list inside the list.

---

# Removing items

```python
servers = ["DC00", "WEB01", "DB02", "APP03", "FS04"]

servers.remove("DB02")       # first matching VALUE (ValueError if missing)
last = servers.pop()         # remove and return the last item: 'FS04'
first = servers.pop(0)       # remove and return by INDEX: 'DC00'
del servers[0]               # delete by index, returns nothing
servers.clear()              # empty the list
```

| You know the... | Use |
|---|---|
| value | `remove(value)` |
| position, and want the item | `pop(index)` |
| position | `del lst[index]` |

---

# Finding things

```python
servers = ["WEB01", "DB02", "APP03", "DB02"]

"DB02" in servers           # True
"XYZ" not in servers        # True
servers.index("DB02")       # 1: first position (ValueError if missing)
servers.count("DB02")       # 2
len(servers)                # 4
```

Check with `in` before calling `index()` or `remove()` if the value might be missing.

---

# Numbers in lists

```python
disk_free = [11, 13, 85, 42, 7]

min(disk_free)                        # 7
max(disk_free)                        # 85
sum(disk_free)                        # 158
sum(disk_free) / len(disk_free)       # 31.6  average
```

`sum` and the average only work on numbers. `min` and `max` also work on strings (alphabetical).

---

# Sorting: two ways

```python
servers = ["WEB01", "APP03", "DB02"]

sorted(servers)              # returns a NEW sorted list
# ['APP03', 'DB02', 'WEB01']    servers itself is unchanged

servers.sort()               # sorts IN PLACE, returns None
servers.sort(reverse=True)   # largest / Z first
```

The classic bug:

```python
servers = servers.sort()     # servers is now None!
```

Rule: **methods that change a list return `None`**.

---

# Reversing

```python
nums = [3, 1, 2]
nums.reverse()           # in place: [2, 1, 3]
nums[::-1]               # new reversed list
list(reversed(nums))     # also a new reversed list
```

---

# Worked example: maintenance list

`examples/03-lists-tuples/maintenance.py`

```python
tonight = ["PROD-WEB01", "PROD-WEB02", "PROD-DB01"]

tonight.append("PROD-APP03")                 # change request approved
tonight.extend(["TEST-WEB01", "TEST-DB01"])  # test servers too
tonight.remove("PROD-DB01")                  # DB team said no

tonight.sort()
print(f"{len(tonight)} servers tonight:")
for_email = ", ".join(tonight)
print(for_email)

first_batch, second_batch = tonight[:3], tonight[3:]
print("Batch 1:", first_batch)
print("Batch 2:", second_batch)
```

---

# References: two names, one list

![w:950](img/aliasing.svg)

---

# Why aliasing matters

```python
defaults = ["dns", "ntp"]
web_services = defaults              # NOT a copy
web_services.append("http")

print(defaults)        # ['dns', 'ntp', 'http']   oops
```

Make a copy when you want an independent list:

```python
web_services = defaults.copy()       # or list(defaults), or defaults[:]
```

`is` tells you whether two names refer to the same object:

```python
>>> web_services is defaults
False
```

---

# Same with function arguments

Passing a list to a function passes a **reference** (module 07):

```python
def add_monitoring(services):
    services.append("snmp")          # changes the caller's list!

mine = ["dns"]
add_monitoring(mine)
print(mine)                          # ['dns', 'snmp']
```

Sometimes that's what you want. Make it obvious when it is.

---

# Nested lists

A list can hold lists: rows of values.

```python
racks = [
    ["WEB01", "WEB02", "WEB03"],     # rack 0
    ["DB01", "DB02"],                # rack 1
    ["FS01"],                        # rack 2
]

racks[1]           # ['DB01', 'DB02']
racks[1][0]        # 'DB01'
len(racks)         # 3 racks
len(racks[0])      # 3 servers in rack 0
racks[2].append("FS02")
```

`copy()` is **shallow**: the inner lists are still shared. Use `copy.deepcopy()` for a full copy.

---

# Unpacking

Assign the items of a list (or tuple) to names in one go:

```python
>>> ip_parts = [10, 30, 2, 227]
>>> a, b, c, d = ip_parts
>>> a
10
>>> first, *rest = ["WEB01", "DB02", "APP03"]
>>> rest
['DB02', 'APP03']
>>> *_, last = ["WEB01", "DB02", "APP03"]
>>> last
'APP03'
```

The number of names must match, unless one has a `*`.

---

# Tuples

![w:950](img/list-vs-tuple.svg)

---

# Working with tuples

```python
endpoint = ("10.0.0.1", 443)          # parentheses
endpoint = "10.0.0.1", 443            # the comma makes the tuple
single = ("WEB01",)                   # one item needs a trailing comma!

host, port = endpoint                 # unpacking
endpoint[0]                           # indexing and slicing work
endpoint[0] = "10.0.0.2"              # TypeError: can't change a tuple
```

Use a tuple when the **position has a meaning**: `(host, port)`, `(width, height)`, `(name, size)`.
Use a list when you have **many of the same kind of thing**.

---

# Lists of tuples

```python
files = [
    ("app.log", 52_400),
    ("backup.zip", 1_250_000),
    ("notes.txt", 820),
]

name, size = files[1]
print(f"{name}: {size:,} bytes")      # backup.zip: 1,250,000 bytes
```

A common shape for "small records" before we meet dictionaries.

---

<!-- _class: compact -->

# Worked example: the largest files

`examples/03-lists-tuples/largest_files.py`

```python
sizes = [52_400, 1_250_000, 820, 98_000, 4_700_000, 15_300]

biggest = sorted(sizes, reverse=True)[:3]
print("Top 3 sizes:", biggest)

total = sum(sizes)
share = sum(biggest) / total
print(f"They are {share:.0%} of {total:,} bytes")

sizes.sort()
middle = sizes[len(sizes) // 2]
print("Median-ish size:", middle)
```

```text
Top 3 sizes: [4700000, 1250000, 98000]
They are 99% of 6,116,520 bytes
Median-ish size: 98000
```

---

# range: a sequence of numbers

```python
>>> list(range(5))          # 0 up to, not including, 5
[0, 1, 2, 3, 4]
>>> list(range(1, 6))       # start, stop
[1, 2, 3, 4, 5]
>>> list(range(0, 20, 5))   # start, stop, step
[0, 5, 10, 15]
>>> list(range(10, 0, -3))
[10, 7, 4, 1]
```

A `range` doesn't store all its numbers, so `range(1_000_000_000)` costs nothing. We'll loop over ranges in module 05.

---

# Common list mistakes

| Mistake | What happens | Fix |
|---|---|---|
| `lst = lst.sort()` | `lst` becomes `None` | `lst.sort()` or `lst = sorted(lst)` |
| `b = a` then change `b` | `a` changes too | `b = a.copy()` |
| `lst[len(lst)]` | `IndexError` | last item is `lst[-1]` |
| `lst.append(a, b)` | `TypeError` | `lst.extend([a, b])` |
| `lst.remove(x)`, `x` missing | `ValueError` | check `if x in lst:` first |

---

# Summary

- Lists: ordered, mutable, any length. Index and slice like strings.
- Add with `append`, `extend`, `insert`; remove with `remove`, `pop`, `del`
- `sorted()` returns a new list; `.sort()` changes the list and returns `None`
- `b = a` shares the list; `a.copy()` makes a new one
- Unpack with `a, b = pair` and `first, *rest = items`
- Tuples are fixed records; a single-item tuple needs a comma

---

# Exercise 03

Folder: `exercises/03-lists-tuples/`

| File | Task |
|---|---|
| `01_server_list.py` | Add, remove, sort, slice a server list |
| `02_disk_stats.py` | Min, max, average and top 3 from a list of numbers |
| `03_copy_or_not.py` | Predict, then fix, an aliasing bug |
| `04_tuples.py` | Unpack `(host, port)` records and format them |
| `05_ticket_queue.py` | Simulate a first-come, first-served ticket queue |

**Suggested time: 50 minutes**
