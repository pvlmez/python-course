# Exercise 04: Dictionaries and sets

**Suggested time: 50 minutes**

Still no loops needed (they're next module): use dict and set methods, `Counter` and `zip`.

## 01_server_dict.py
One server as a dictionary: print values, update one, add keys, read a key that may not
exist without crashing, remove a key, and list keys, values and items.

## 02_lookups.py
**Part A:** a port-number-to-service lookup. Look up known and unknown ports with a default.
**Part B:** build a department-to-owner lookup from two lists with `dict(zip(...))`, add a
department, and update two owners in one call with `update()`.

## 03_nested_config.py
A nested configuration (dicts inside dicts, and a list). Read the SMTP host, change the
port, add an admin email, and safely read a setting from a section that doesn't exist.

**Stretch:** `config.get("proxy", {}).get("host", "none")`: explain why the `{}` is needed.

## 04_counting.py
Use `collections.Counter` to count operating systems and ticket statuses. Print the counts,
the two most common, and the total. Then answer: how many tickets are **not** closed?

## 05_reconcile.py
Three systems each list servers: the CMDB, monitoring and backup. Using sets, answer:
1. How many unique servers does the CMDB have? (It has duplicates.)
2. Which CMDB servers are not monitored?
3. Which CMDB servers are not backed up?
4. Which servers are in all three?
5. Which servers appear in monitoring or backup but not in the CMDB?

**Stretch:** which servers appear in exactly one of monitoring and backup (`^`)?
