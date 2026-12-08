# Exercise 04.5: reconcile three server lists

cmdb = ["PROD-WEB01", "PROD-DB02", "TEST-APP03", "DEV-FS04", "PROD-APP05", "PROD-WEB01", "PROD-DB02"]
monitoring = ["PROD-WEB01", "PROD-DB02", "PROD-APP05", "PROD-LB09"]
backup = ["PROD-DB02", "PROD-APP05", "DEV-FS04", "PROD-FS10"]

# TODO: make three sets
# TODO 1: unique servers in the CMDB
# TODO 2: in the CMDB but not monitored
# TODO 3: in the CMDB but not backed up
# TODO 4: in all three
# TODO 5: in monitoring or backup, but not in the CMDB
# Print every answer sorted.
