# Exercise 08.1: this script has six bugs.
# Run it, read the error, fix ONE bug, run again. Repeat until it works.

servers = [
    {"hostname": "PROD-WEB01", "disk_free_pct": 11},
    {"hostname": "PROD-FS02", "disk_free_pct": 4},
    {"hostname": "TEST-APP03", "disk_free_pct": 85},
]


def status(free_pct)
    if free_pct < 10:
        return "CRITICAL"
    else free_pct < 25:
        return "WARNING"
    return "OK"


critical_count = 0
for srv in servers:
    s = status(srv["disk_free"])
    if s = "CRITICAL":
        critical_count += 1
    print(srv["hostname"] + ": " + s + " (" + srv["disk_free_pct"] + "%)")

print("{critical_count} critical server(s)")
