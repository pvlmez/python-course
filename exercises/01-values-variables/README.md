# Exercise 01: Values, types and variables

**Suggested time: 45 minutes**

## 01_disk_report.py
A drive has 500 GB in total and 412.3 GB used. Calculate the free space in GB and as a
percentage, then print:

```text
Drive C: free 87.7 GB of 500 GB (17.5 %)
Low on space: True
```

"Low on space" is `True` when less than 20 % is free. You don't need `if`: a comparison is
already `True` or `False`. Use `round(value, 1)` for one decimal.

**Stretch:** also print `Needs attention: True` when the drive is low on space **and** is the
system drive (`drive == "C:"`).

## 02_uptime.py
Ask the user for an uptime in seconds and print it as days, hours, minutes and seconds.

```text
Uptime in seconds: 1234567
14 days, 6 hours, 56 minutes, 7 seconds
```

Use `//` and `%`. 86,400 seconds in a day, 3,600 in an hour.

**Stretch:** do each step with `divmod()`, which returns both results at once.

## 03_transfer_time.py
Ask for a file size in GB and a link speed in Mbit/s, and print the estimated copy time in
minutes, rounded to one decimal.

- 1 GB = 1024³ bytes; 1 byte = 8 bits
- 1 Mbit/s = 1,000,000 bits per second (networks count in thousands)

```text
Size in GB: 50
Speed in Mbit/s: 100
About 71.6 minutes
```

**Stretch:** print the time as whole hours and remaining minutes: `1 h 12 min`. (Round the
minutes up with `math.ceil`.)

## 04_subnet_size.py
An IPv4 network with prefix length `/n` has `2 ** (32 - n)` addresses. Two of them (network
and broadcast) can't be used by hosts. Ask for a prefix length and print both numbers:

```text
Prefix length: 24
Addresses: 256
Usable hosts: 254
```

**Stretch:** how many `/24` networks fit in a `/16`? And how many `/27`s in a `/24`?

## 05_predict.py
Twelve expressions. For each one, **write down your prediction** in the comment first, then
run the file and compare. Look up any you got wrong.
