# Exercise 04.5: reconcile three server lists (solution)

cmdb = ["PROD-WEB01", "PROD-DB02", "TEST-APP03", "DEV-FS04", "PROD-APP05", "PROD-WEB01", "PROD-DB02"]
monitoring = ["PROD-WEB01", "PROD-DB02", "PROD-APP05", "PROD-LB09"]
backup = ["PROD-DB02", "PROD-APP05", "DEV-FS04", "PROD-FS10"]

c, m, b = set(cmdb), set(monitoring), set(backup)

print("1. Unique in CMDB:", len(c), sorted(c))
print("2. Not monitored:", sorted(c - m))
print("3. Not backed up:", sorted(c - b))
print("4. In all three:", sorted(c & m & b))
print("5. Unknown to CMDB:", sorted((m | b) - c))
print("Stretch, in exactly one of monitoring/backup:", sorted(m ^ b))
