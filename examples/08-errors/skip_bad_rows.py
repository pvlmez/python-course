# Worked example 08: process good records, skip and report bad ones.
#
# Try:
#   - add the row "DB09,-5": it parses fine. Should it? Raise a ValueError for negative RAM.
#   - add the row "WEB10,64,extra": which error do you get?

rows = ["WEB01,64", "DB02,128", "APP03,lots", "FS04", "LB05,8"]

total_ram, problems = 0, []
for line_no, line in enumerate(rows, start=1):
    try:
        host, ram = line.split(",")
        total_ram += int(ram)
    except ValueError as e:
        problems.append(f"line {line_no}: {line!r} ({e})")

print("Total RAM:", total_ram)
print(f"{len(problems)} bad line(s):")
for p in problems:
    print("  ", p)
