---
marp: true
theme: default
paginate: true
header: "Python for IT Automation"
footer: "01 Values, types and variables"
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

# Module 01
## Values, types and variables

Numbers, booleans, None, and how names work

---

# In this module

- Values and their **types**
- Variables: names that refer to values
- Numbers: `int` and `float`, arithmetic, precedence
- Booleans, comparisons and logic
- `None`
- Converting between types
- Worked examples: uptime and file transfer times

---

# Everything is an object

Every value in Python is an **object**, and every object has a **type**.

```python
>>> type(42)
<class 'int'>
>>> type(3.5)
<class 'float'>
>>> type("PROD-WEB01")
<class 'str'>
>>> type(True)
<class 'bool'>
>>> type(None)
<class 'NoneType'>
```

The type decides what you can do with the value.

---

# The core types

| Type | Example | Used for |
|---|---|---|
| `int` | `42`, `-7`, `1_000_000` | Whole numbers: counts, ports, IDs |
| `float` | `3.14`, `0.5`, `1e6` | Numbers with a fraction: percentages, sizes in GB |
| `str` | `"PROD-WEB01"`, `'a'` | Text (module 02) |
| `bool` | `True`, `False` | Yes/no answers |
| `NoneType` | `None` | "No value here" |

Later: `list`, `tuple`, `dict`, `set` (modules 03 and 04).

---

# Variables

```python
hostname = "PROD-WEB01"
port = 443
load = 0.75
is_up = True
```

![w:900](img/names-and-objects.svg)

---

# Assignment is not "equals"

`=` means **make this name refer to that value**.

![w:950](img/rebinding.svg)

The right-hand side is worked out first, then the name is attached to the result.

---

# Variables have no fixed type

```python
value = 42          # value refers to an int
value = "forty"     # now it refers to a str
```

Python allows this, but it makes code hard to follow.
**Keep one meaning per name.**

```python
>>> count
NameError: name 'count' is not defined
```

A name must be assigned before it is used.

---

# Naming rules and style

- Letters, digits and `_`; cannot start with a digit
- **Case-sensitive**: `Host` and `host` are different names
- Not a keyword: `if`, `for`, `class`, `def`, `True`, `None`, `import`...

**Style (PEP 8):**

| Kind | Style | Example |
|---|---|---|
| variables, functions | `snake_case` | `disk_free_pct` |
| constants | `UPPER_CASE` | `MAX_RETRIES = 3` |
| classes | `CapWords` | `ServerReport` |

Good names say what the value **means**: `free_gb`, not `x` or `fg`.

---

# Handy assignment forms

```python
# several names at once
host, port = "PROD-WEB01", 443

# swap two values
a, b = b, a

# the same value to several names
retries = attempts = 0

# augmented assignment
count = count + 1    # long form
count += 1           # same thing
total -= 5
size *= 2
size /= 1024
```

---

# Integers

```python
>>> 10 + 3
13
>>> 10 - 3
7
>>> 10 * 3
30
>>> 2 ** 10              # power
1024
>>> 1_073_741_824        # underscores for readability
1073741824
>>> 2 ** 100             # ints have no size limit
1267650600228229401496703205376
```

---

# Three kinds of division

```python
>>> 17 / 5       # true division: ALWAYS a float
3.4
>>> 17 // 5      # floor division: whole part
3
>>> 17 % 5       # modulo: the remainder
2
>>> divmod(17, 5)   # both at once
(3, 2)
```

`//` and `%` together are perfect for splitting units:
**seconds into minutes and seconds**, bytes into blocks, items into pages.

---

# Worked example: uptime

`examples/01-values-variables/uptime.py`

```python
uptime_seconds = 1_234_567

days = uptime_seconds // 86_400            # 86,400 seconds in a day
remaining = uptime_seconds % 86_400

hours = remaining // 3_600
remaining = remaining % 3_600

minutes = remaining // 60
seconds = remaining % 60

print("Up for", days, "days", hours, "hours", minutes, "minutes", seconds, "seconds")
```

```text
Up for 14 days 6 hours 56 minutes 7 seconds
```

---

# Floats

```python
>>> 7 / 2
3.5
>>> 1.5e3            # scientific notation: 1.5 × 10³
1500.0
>>> 0.1 + 0.2
0.30000000000000004
```

Floats are stored in binary, so some decimals can't be exact.

- Fine for sizes, percentages, averages
- **Round when you display**: `round(0.1 + 0.2, 2)` → `0.3`
- Never compare floats with `==`. Use `abs(a - b) < 0.0001` or `math.isclose(a, b)`.
- For money, use the `decimal` module

---

# Mixing ints and floats

```python
>>> 10 + 2.5         # int + float gives float
12.5
>>> 10 / 2           # / always gives float
5.0
>>> int(7.9)         # int() cuts off the fraction
7
>>> round(7.5)       # round() rounds to nearest even on a tie!
8
>>> round(6.5)
6
>>> round(3.14159, 2)
3.14
```

---

# Useful number functions

```python
>>> abs(-12)              # absolute value
12
>>> min(3, 8, 1)          # smallest
1
>>> max(3, 8, 1)          # largest
8
>>> import math
>>> math.ceil(4.1)        # round up
5
>>> math.floor(4.9)       # round down
4
>>> math.sqrt(16)
4.0
```

`math.ceil` is handy for "how many X do I need?": disks, pages, batches.

---

# Operator precedence

![w:950](img/operator-precedence.svg)

When in doubt, **add parentheses**. They cost nothing and help the reader.

---

# Worked example: how long will the copy take?

`examples/01-values-variables/transfer_time.py`

```python
size_gb = 50
speed_mbit = 100                      # network speed in megabits per second

size_bits = size_gb * 1024 ** 3 * 8   # GB → bytes → bits
speed_bits = speed_mbit * 1_000_000   # network speeds use 1000, not 1024

seconds = size_bits / speed_bits
minutes = seconds / 60

print("Transfer takes about", round(minutes, 1), "minutes")
```

```text
Transfer takes about 71.6 minutes
```

Note the **units** in the names and comments. Most bugs in calculations are unit bugs.

---

# Booleans

Two values: `True` and `False` (capital letter!).

```python
>>> is_up = True
>>> type(is_up)
<class 'bool'>
>>> True + True          # bools are a kind of int: True is 1
2
```

You'll rarely type `True`/`False` directly. They come from **comparisons**.

---

# Comparisons

| Operator | Meaning | Example | Result |
|---|---|---|---|
| `==` | equal | `5 == 5` | `True` |
| `!=` | not equal | `5 != 4` | `True` |
| `<` `>` | less / greater | `3 < 8` | `True` |
| `<=` `>=` | or equal | `8 >= 8` | `True` |

```python
>>> free_pct = 8
>>> 0 <= free_pct <= 100     # chained comparison
True
>>> "abc" == "ABC"           # text comparison is case-sensitive
False
```

`=` assigns, `==` compares. Mixing them up is the most common beginner bug.

---

# Logical operators

```python
>>> disk_low = True
>>> is_prod = False
>>> disk_low and is_prod     # True only if BOTH are True
False
>>> disk_low or is_prod      # True if AT LEAST ONE is True
True
>>> not is_prod              # flips True/False
True
```

| `a` | `b` | `a and b` | `a or b` |
|---|---|---|---|
| True | True | True | True |
| True | False | False | True |
| False | True | False | True |
| False | False | False | False |

---

# Short-circuit evaluation

`and` and `or` stop as soon as the answer is known.

```python
count = 0
# without short-circuit this would divide by zero:
if count > 0 and total / count > 10:
    print("high average")
```

- `a and b`: if `a` is false, `b` is never evaluated
- `a or b`: if `a` is true, `b` is never evaluated

Use it to put the cheap or protective test first.

---

# None: "no value"

```python
last_login = None            # we don't know yet

if last_login is None:
    print("User has never logged in")
```

- `None` is its own type, with exactly one value
- Use `is None` / `is not None` to test for it, not `==`
- Functions that don't return anything give back `None` (module 07)
- Common meaning: "missing", "not set yet", "not applicable"

---

# Converting between types

![w:1000](img/type-conversion.svg)

```python
>>> int("42") + 1
43
>>> float("3.5")
3.5
>>> str(443)
'443'
>>> int("  42  ")       # surrounding spaces are fine
42
```

---

# Conversion gotchas

```python
>>> int("3.5")
ValueError: invalid literal for int() with base 10: '3.5'
>>> int(float("3.5"))
3
>>> bool("False")       # any non-empty text is True!
True
>>> bool("")
False
>>> "Disk: " + 80
TypeError: can only concatenate str (not "int") to str
>>> "Disk: " + str(80)
'Disk: 80'
```

---

# input() always returns text

```python
size = input("Size in GB: ")       # user types 500
print(size * 2)                    # 500500  (text repeated!)

size = int(input("Size in GB: "))  # convert straight away
print(size * 2)                    # 1000
```

Convert input **as soon as you read it**, so the rest of the code works with the right type.

What happens if the user types `abc`? We'll handle that properly in module 08.

---

# Checking types

```python
>>> isinstance(42, int)
True
>>> isinstance(3.5, (int, float))   # either type
True
>>> type(42) == int                  # works, but isinstance is preferred
True
```

You need this less than you'd think. Most code just converts input once and trusts it after that.

---

# Constants

Python has no real constants. By convention, `UPPER_CASE` names mean "don't change this":

```python
WARN_PCT = 25
CRIT_PCT = 10
BYTES_PER_GB = 1024 ** 3

free_pct = 18
print(free_pct < WARN_PCT)
```

Put them at the top of the script. Changing a threshold is then a one-line edit.

---

# Summary

- Every value has a type: `int`, `float`, `str`, `bool`, `None`
- A variable is a name that refers to a value; `=` binds the name
- `/` gives float, `//` floor, `%` remainder, `**` power
- Comparisons give `bool`; combine with `and`, `or`, `not`
- Test for `None` with `is None`
- Convert with `int()`, `float()`, `str()`; `input()` always returns text

---

# Exercise 01

Folder: `exercises/01-values-variables/`

| File | Task |
|---|---|
| `01_disk_report.py` | Free space in GB and percent, and a low-space flag |
| `02_uptime.py` | Convert seconds of uptime into days, hours, minutes |
| `03_transfer_time.py` | Ask for size and speed, estimate copy time |
| `04_subnet_size.py` | Hosts in a subnet from its prefix length |
| `05_predict.py` | Predict the output of 12 expressions, then run them |

**Suggested time: 45 minutes**
