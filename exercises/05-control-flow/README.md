# Exercise 05: Control flow

**Suggested time: 60 minutes**

## 01_disk_status.py
Loop over the servers and print a status for each one: below 10 % free is `CRITICAL`,
below 25 % is `WARNING`, otherwise `OK`.

```text
PROD-WEB01    11%  WARNING
PROD-FS02      4%  CRITICAL
...
2 critical: PROD-FS02, TEST-WEB06
```

**Stretch:** count each status in a dict: `{'OK': 4, 'WARNING': 2, 'CRITICAL': 2}`. Then
print only the servers that are not OK, using `continue`.

## 02_group_by_env.py
With one loop and dictionaries, work out per environment: the number of servers, the total
RAM, and the list of hostnames. Print them sorted by environment.

```text
env   servers  ram_gb  hosts
dev         2       8  DEV-APP04, DEV-WEB08
prod        3     160  PROD-WEB01, PROD-FS02, PROD-APP07
test        3      40  TEST-APP03, TEST-DB05, TEST-WEB06
```

**Stretch:** the average disk-free percentage per environment.

## 03_find_first.py
1. Find the **first** server with less than 5 % free, using `break`. Print it, or "none".
2. Search for a server in the `staging` environment. Use a `for ... else` to print
   "No staging servers" when there isn't one.
3. Find the server that was patched **longest ago**. (ISO dates compare correctly as text.)

## 04_password_check.py
Keep asking for a new password until it meets the policy. For each failed attempt, print
**every** rule it breaks:
- at least 12 characters
- an upper case letter, a lower case letter and a digit
- must not contain the word "password" (in any case)

Useful: `len()`, a loop over the characters with `c.isupper()`, `c.islower()`, `c.isdigit()`, `.lower()`, `break`.

**Stretch:** at most 3 attempts, then print "Too many attempts".

## 05_menu.py
A small interactive menu that loops until the user chooses `q`:

```text
1) list servers   2) add server   3) remove server   q) quit
Choice:
```

Use `while True`, `input()`, and `match` (or `if/elif`). Adding a server that already exists
or removing one that doesn't should print a friendly message, not crash.

## 06_patch_window.py
Racks are patched on different nights. Assign the racks to the nights in turn (rack 1 to
Monday, rack 2 to Tuesday, rack 3 to Monday...) using `enumerate` and `%`. Then, with a
nested loop, print every night followed by every server patched that night.

```text
Monday
  rack A: WEB01
  rack A: WEB02
  rack C: FS01
Tuesday
  rack B: DB01
  ...
```
