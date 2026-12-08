# Exercise 03: Lists and tuples

**Suggested time: 50 minutes**

No loops yet: everything here can be done with list methods, functions and slicing.

## 01_server_list.py
Work through the numbered TODOs: count, first and last, append, remove, membership test,
sorting, and slicing.

**Stretch:** print the sorted list as one comma-separated line, ready to paste into an email.

## 02_disk_stats.py
From a list of disk-free percentages, print the minimum, maximum, average (one decimal),
the list sorted from low to high, and the **three lowest** values.

**Stretch:** the median: sort, then take the middle item (`len(values) // 2`). For an even
number of items, average the two middle ones.

## 03_copy_or_not.py
The script builds service lists for two server roles from a shared baseline. Run it and
look at the output: the baseline is wrong. **Predict why before you change anything.** Then
fix it so the baseline stays `['dns', 'ntp']`.

**Stretch:** the second half uses a nested list. Why doesn't `.copy()` fix it? Use
`copy.deepcopy()`.

## 04_tuples.py
Work with `(host, port)` tuples: unpack them, format them as `host:port`, swap two
variables, use `*` to split a list into first, middle and last, and find out why
`("WEB01")` is not a tuple.

## 05_ticket_queue.py
Simulate a help-desk queue with a list: new tickets join the end (`append`), the next ticket
is taken from the front (`pop(0)`), and an urgent ticket jumps the queue (`insert(0, ...)`).
Follow the TODOs and print the queue after each step.

**Stretch:** `collections.deque` is built for queues. Rewrite it with `deque`, `append` and
`popleft`.
