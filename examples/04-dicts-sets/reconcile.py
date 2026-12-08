# Worked example 04: reconcile two inventories with sets.
#
# Try:
#   - add a third list, "backup", and find servers that are monitored but not backed up
#   - use ^ to list servers that appear in exactly one of the two systems

cmdb = ["PROD-WEB01", "PROD-DB02", "TEST-APP03", "DEV-FS04", "PROD-WEB01"]
monitoring = ["PROD-WEB01", "PROD-DB02", "PROD-LB09"]

in_cmdb = set(cmdb)
monitored = set(monitoring)

print("Duplicates in CMDB:", len(cmdb) - len(in_cmdb))
print("Not monitored:     ", sorted(in_cmdb - monitored))
print("Unknown to CMDB:   ", sorted(monitored - in_cmdb))
print("All good:          ", sorted(in_cmdb & monitored))
