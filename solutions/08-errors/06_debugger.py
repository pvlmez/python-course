# Exercise 08.6: find the bug with the debugger (solution)
# In the Variables pane, total jumps 64 -> 32 -> 16 -> 8 instead of growing:
# the loop REPLACES total instead of adding to it.

servers = [
    {"hostname": "PROD-WEB01", "ram_gb": 64},
    {"hostname": "PROD-FS02", "ram_gb": 32},
    {"hostname": "TEST-APP03", "ram_gb": 16},
    {"hostname": "DEV-APP04", "ram_gb": 8},
]

total = 0
count = 0
for srv in servers:
    total += srv["ram_gb"]          # FIX: was total = srv["ram_gb"]
    count += 1

print(f"Average RAM: {total / count:.1f} GB over {count} servers")
