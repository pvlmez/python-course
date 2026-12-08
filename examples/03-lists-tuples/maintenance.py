# Worked example 03: maintain a list of servers for tonight's maintenance.
#
# Try:
#   - insert "PROD-LB01" at the front, because the load balancer goes first
#   - what happens if you remove() a server that isn't in the list?

tonight = ["PROD-WEB01", "PROD-WEB02", "PROD-DB01"]

tonight.append("PROD-APP03")                 # change request approved
tonight.extend(["TEST-WEB01", "TEST-DB01"])  # test servers too
tonight.remove("PROD-DB01")                  # DB team said no

tonight.sort()
print(f"{len(tonight)} servers tonight:")
for_email = ", ".join(tonight)
print(for_email)

first_batch, second_batch = tonight[:3], tonight[3:]
print("Batch 1:", first_batch)
print("Batch 2:", second_batch)
