# Exercise 03.3: copy or not?

baseline = ["dns", "ntp"]

web = baseline
web.append("http")

db = baseline
db.append("sql")

print("web:", web)
print("db:", db)
print("baseline:", baseline)     # expected ['dns', 'ntp']... is it?

# TODO: predict what is wrong, then fix it


# Stretch: a nested list
racks = [["WEB01", "WEB02"], ["DB01"]]
backup = racks.copy()
backup[0].append("WEB03")
print("racks:", racks)           # did racks change?
