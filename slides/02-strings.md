---
marp: true
theme: default
paginate: true
header: "Python for IT Automation"
footer: "02 Strings"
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

# Module 02
## Strings

Working with text: the thing IT scripts do most

---

# In this module

- Creating strings: quotes, escapes, raw strings, multi-line
- Indexing and slicing
- Immutability
- String methods: cleaning, searching, splitting, joining
- f-strings and the format mini-language
- Worked examples: cleaning hostnames, building a report line

---

# Creating strings

```python
host = "PROD-WEB01"
owner = 'Web team'              # single or double quotes: same thing
msg = "It's down"               # use the other quote inside
msg = 'He said "reboot it"'
empty = ""
```

Pick one style (double quotes are common) and stick with it.

---

# Escape sequences

A backslash `\` starts a special character:

| Escape | Means |
|---|---|
| `\n` | new line |
| `\t` | tab |
| `\\` | a single backslash |
| `\"` `\'` | a quote inside the same quotes |

```python
>>> print("Line one\nLine two")
Line one
Line two
>>> print("C:\new\table")        # surprise: \n and \t!
C:
ew	able
```

---

# Raw strings for Windows paths

Put `r` in front: backslashes are taken literally.

```python
path = r"C:\new\table"           # exactly what you typed
unc = r"\\fileserver\share\IT"

path = "C:/new/table"            # forward slashes also work on Windows
```

Module 10 introduces `pathlib`, which removes most path headaches.

---

# Multi-line strings

Triple quotes keep line breaks:

```python
banner = """
=============================
  Nightly disk report
=============================
"""
print(banner)
```

Also used for **docstrings**: the help text of a function (module 07).

---

# Strings are sequences of characters

![w:1000](img/string-indexing.svg)

---

# Indexing

```python
>>> host = "PROD-WEB01"
>>> host[0]          # first character: positions start at 0
'P'
>>> host[4]
'-'
>>> host[-1]         # negative counts from the end
'1'
>>> host[-2]
'0'
>>> host[10]
IndexError: string index out of range
>>> len(host)        # number of characters
10
```

The last index is always `len(s) - 1`.

---

# Slicing: `s[start:stop:step]`

```python
>>> host = "PROD-WEB01"
>>> host[0:4]        # from 0 up to, NOT including, 4
'PROD'
>>> host[:4]         # start defaults to 0
'PROD'
>>> host[5:]         # stop defaults to the end
'WEB01'
>>> host[-2:]        # last two characters
'01'
>>> host[::2]        # every second character
'PO-E0'
>>> host[::-1]       # reversed
'10BEW-DORP'
```

Slices never raise `IndexError`: `host[5:100]` gives `'WEB01'`.

---

# Why "up to but not including"?

- `s[:n]` is the first `n` characters
- `s[n:]` is everything after them
- `s[:n] + s[n:] == s`, always
- `stop - start` is the length of the slice

```python
>>> host[:4] + host[4:]
'PROD-WEB01'
```

---

# Strings are immutable

![w:950](img/string-immutable.svg)

```python
>>> host[0] = "D"
TypeError: 'str' object does not support item assignment
```

To "change" a string, build a new one and reassign the name.

---

# Joining strings

```python
>>> "PROD" + "-" + "WEB01"        # concatenation with +
'PROD-WEB01'
>>> "-" * 30                       # repetition with *
'------------------------------'
>>> "Port: " + str(443)            # + needs str on both sides
'Port: 443'
```

For anything more than two pieces, use an **f-string** (coming up).

---

# Cleaning: strip and case

```python
>>> raw = "  Prod-Web01.Corp.Example.COM \n"
>>> raw.strip()               # remove whitespace at both ends
'Prod-Web01.Corp.Example.COM'
>>> raw.strip().lower()       # methods can be chained
'prod-web01.corp.example.com'
>>> "web01".upper()
'WEB01'
>>> "jane smith".title()
'Jane Smith'
>>> "xxPRODxx".strip("x")     # strip given characters
'PROD'
```

`lstrip()` and `rstrip()` clean only the left or right end.

---

# Searching

```python
>>> host = "prod-web01.corp.example.com"
>>> "web" in host                 # is it anywhere?
True
>>> host.startswith("prod")
True
>>> host.endswith((".com", ".net"))   # any of several
True
>>> host.find(".")                # index of first match, -1 if none
10
>>> host.index(".")               # like find, but error if missing
10
>>> host.count(".")
3
```

---

# Replacing

```python
>>> "prod-web01.corp.example.com".replace(".corp.example.com", "")
'prod-web01'
>>> "a,b,,c".replace(",,", ",")
'a,b,c'
>>> "10.0.0.1".replace(".", "-")
'10-0-0-1'
```

`replace` returns a new string and replaces **every** match. Give a count to limit it: `s.replace(".", "-", 1)`.

---

# Splitting

```python
>>> "10.30.2.227".split(".")
['10', '30', '2', '227']
>>> "  PROD   WEB01  ok ".split()          # no argument: any whitespace
['PROD', 'WEB01', 'ok']
>>> "key=value=more".split("=", 1)         # at most 1 split
['key', 'value=more']
>>> "prod-web01.corp.example.com".partition(".")
('prod-web01', '.', 'corp.example.com')
>>> "line 1\nline 2\n".splitlines()
['line 1', 'line 2']
```

`split` gives a **list** (module 03).

---

# Joining a list into a string

```python
>>> parts = ["10", "30", "2", "227"]
>>> ".".join(parts)
'10.30.2.227'
>>> ", ".join(["WEB01", "DB02", "APP03"])
'WEB01, DB02, APP03'
>>> "\n".join(["line 1", "line 2"])
'line 1\nline 2'
```

The separator comes first: `separator.join(list_of_strings)`.
Everything in the list must already be a string.

---

# Testing what's inside

```python
>>> "443".isdigit()
True
>>> "4a3".isdigit()
False
>>> "WEB".isalpha()
True
>>> "web01".isalnum()
True
>>> "   ".isspace()
True
>>> "PROD".isupper()
True
```

Useful for validating input before converting it.

---

# Worked example: clean a hostname

`examples/02-strings/clean_hostname.py`

```python
raw = "  Prod-Web01.Corp.Example.COM \n"

fqdn = raw.strip().lower()                   # 'prod-web01.corp.example.com'
short, _, domain = fqdn.partition(".")       # split at the first dot
short = short.upper()                        # 'PROD-WEB01'
env, _, role_num = short.partition("-")      # 'PROD', 'WEB01'
role = role_num.rstrip("0123456789")         # 'WEB'
number = int(role_num[len(role):])           # 1

print("FQDN:", fqdn)
print("Short:", short, "| Domain:", domain)
print("Env:", env, "| Role:", role, "| Number:", number)
```

`_` is a conventional name for "a value I don't need".

---

# f-strings

Put `f` before the opening quote, and expressions inside `{}`:

```python
host = "PROD-WEB01"
free = 7.456

print(f"{host} has {free}% free")             # PROD-WEB01 has 7.456% free
print(f"{host} has {free:.1f}% free")         # PROD-WEB01 has 7.5% free
print(f"{host.lower()} has {100 - free:.0f}% used")
```

Any expression works inside `{}`: variables, maths, method calls.

---

# The format mini-language

![w:900](img/fstring-anatomy.svg)

---

# Format spec examples

| Code | Value | Result |
|---|---|---|
| `f"{x:.2f}"` | `3.14159` | `3.14` |
| `f"{x:,}"` | `1234567` | `1,234,567` |
| `f"{x:,.1f}"` | `1234567.89` | `1,234,567.9` |
| `f"{x:.0%}"` | `0.175` | `18%` |
| `f"{x:>8}"` | `"WEB01"` | `   WEB01` |
| `f"{x:<8}\|"` | `"WEB01"` | `WEB01   \|` |
| `f"{x:^9}"` | `"OK"` | `   OK    ` |
| `f"{x:05}"` | `42` | `00042` |
| `f"{x:x}"` | `255` | `ff` |
| `f"{x=}"` | `7` | `x=7` (handy for debugging) |

---

# Worked example: a fixed-width report

`examples/02-strings/report_lines.py`

```python
print(f"{'Host':<12}{'Free GB':>10}{'Free %':>9}")
print("-" * 31)

host, free_gb, total_gb = "PROD-WEB01", 87.7, 500
print(f"{host:<12}{free_gb:>10.1f}{free_gb / total_gb:>9.1%}")

host, free_gb, total_gb = "PROD-DB02", 1204.25, 2048
print(f"{host:<12}{free_gb:>10,.1f}{free_gb / total_gb:>9.1%}")
```

```text
Host           Free GB   Free %
-------------------------------
PROD-WEB01        87.7    17.5%
PROD-DB02      1,204.2    58.8%
```

---

# Comparing strings

```python
>>> "web01" == "WEB01"                      # case matters
False
>>> "web01".lower() == "WEB01".lower()      # compare case-insensitively
True
>>> "apple" < "banana"                      # alphabetical (by character code)
True
>>> "10" < "9"                              # text, not numbers!
True
>>> "2026-11-03" < "2026-12-01"             # ISO dates sort correctly as text
True
```

---

# Unicode and encodings (briefly)

- Python strings are **Unicode**: `"Müller"`, `"Dubois-Éric"`, `"東京"` all work
- Files on disk are **bytes**: an *encoding* turns text into bytes and back
- Use **UTF-8**, and always say so when opening files (module 10)

```python
>>> "Müller".encode("utf-8")
b'M\xc3\xbcller'
>>> len("Müller")
6
```

---

# Summary

- Quotes, escapes, `r"..."` for Windows paths, `"""` for multi-line
- Index from 0; negative indexes count from the end; slices stop **before** `stop`
- Strings are immutable: methods return new strings
- Clean with `strip`, `lower`, `upper`, `replace`
- Search with `in`, `startswith`, `find`; split with `split`, `partition`; join with `sep.join()`
- Format with f-strings: `{value:>10,.2f}`

---

# Exercise 02

Folder: `exercises/02-strings/`

| File | Task |
|---|---|
| `01_hostname_cleanup.py` | Pull FQDN, short name, domain and environment out of a messy value |
| `02_slicing.py` | Get parts of a serial number and a timestamp with slices |
| `03_ip_parts.py` | Split an IP address, check each part, rebuild it |
| `04_report_line.py` | Print an aligned table with f-string formatting |
| `05_username.py` | Build usernames and email addresses from full names |

**Suggested time: 50 minutes**
