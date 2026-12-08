# Exercise 08.4: parse messy records (solution)

raw_lines = [
    "PROD-WEB01,11",
    "PROD-FS02,4",
    "TEST-APP03",
    "DEV-APP04,eighty",
    "",
    "PROD-DB05, 23 ",
    "TEST-WEB06,12,extra",
]

good = []
skipped = 0
for number, line in enumerate(raw_lines, start=1):
    try:
        host, pct_text = line.split(",")       # ValueError if not exactly 2 parts
        pct = int(pct_text.strip())            # ValueError if not a number
    except ValueError as e:
        print(f"line {number}: {line!r} skipped: {e}")
        skipped += 1
        continue
    good.append((host.strip(), pct))

print(f"{len(good)} good, {skipped} skipped")
print(good)
