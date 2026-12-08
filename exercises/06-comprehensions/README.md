# Exercise 06: Comprehensions and iteration

**Suggested time: 45 minutes**

## 01_rewrite_loops.py
Five working loops. Rewrite each one as a single comprehension (or a generator expression
inside `sum`/`any`/`max`). The `assert` lines check your version gives the same result.

## 02_clean_list.py
Someone pasted a list of servers: `"  web01, DB02,,app03 , ,FS04  ,web01"`.
In **one expression each**, produce:
1. the cleaned list: stripped, upper case, no blanks: `['WEB01', 'DB02', 'APP03', 'FS04', 'WEB01']`
2. the unique names, sorted: `['APP03', 'DB02', 'FS04', 'WEB01']`
3. the fully qualified names: `'WEB01.corp.example.com'`, ...

## 03_lookup_dicts.py
With dict comprehensions, build from the server list:
1. hostname → IP
2. IP → hostname (the reverse)
3. hostname → `"LOW"` or `"OK"` (below 15 % free is LOW)
4. environment → number of servers (hint: loop over the **set** of environments)

## 04_sorting.py
1. Hostnames sorted by RAM, largest first
2. Servers sorted by environment, then by hostname within each environment
3. The three servers with the least free disk
4. The server with the most RAM, and the one with the least, using `max`/`min` with `key=`
5. Sort `["web01", "DB02", "App03"]` case-insensitively

**Stretch:** sort by environment, and within each environment by RAM **descending**.

## 05_checks.py
Answer each with `any`, `all`, `min`, `max` or `sum` and a generator expression:
1. Is any server below 5 % free?
2. Are all servers patched on or after `"2026-06-01"`?
3. Does every IP start with `"10."`?
4. Total RAM of the test servers
5. The longest hostname
6. Is every hostname upper case?
