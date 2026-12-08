# Exercise 08.1: fixed version (solution).
# Bugs that were fixed are marked with "FIX".

servers = [
    {"hostname": "PROD-WEB01", "disk_free_pct": 11},
    {"hostname": "PROD-FS02", "disk_free_pct": 4},
    {"hostname": "TEST-APP03", "disk_free_pct": 85},
]


def status(free_pct):                       # FIX 1: missing colon
    if free_pct < 10:
        return "CRITICAL"
    elif free_pct < 25:                     # FIX 2: was "else free_pct < 25"
        return "WARNING"
    return "OK"


critical_count = 0
for srv in servers:
    s = status(srv["disk_free_pct"])        # FIX 3: key was "disk_free"
    if s == "CRITICAL":                     # FIX 4: = instead of ==
        critical_count += 1
    print(srv["hostname"] + ": " + s + " (" + str(srv["disk_free_pct"]) + "%)")   # FIX 5: str()

print(f"{critical_count} critical server(s)")   # FIX 6: missing f prefix
