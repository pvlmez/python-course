# Exercise 03.3: copy or not? (solution)
#
# web = baseline does not copy the list: both names refer to the SAME list,
# so every append changed the baseline too. Copy it instead.

import copy

baseline = ["dns", "ntp"]

web = baseline.copy()
web.append("http")

db = list(baseline)          # another way to copy
db.append("sql")

print("web:", web)
print("db:", db)
print("baseline:", baseline)

# Stretch: .copy() is shallow. The outer list is new, but the inner lists are shared.
racks = [["WEB01", "WEB02"], ["DB01"]]
backup = copy.deepcopy(racks)
backup[0].append("WEB03")
print("racks:", racks)
print("backup:", backup)
