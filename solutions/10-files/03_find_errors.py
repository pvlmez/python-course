# Exercise 10.3: collect ERROR lines from every log (solution)
from pathlib import Path

logs = Path("data/logs")
out = Path("output/all_errors.txt")
out.parent.mkdir(parents=True, exist_ok=True)

total = 0
with open(out, "w", encoding="utf-8") as dest:
    for log in sorted(logs.glob("*.log")):
        found = 0
        with open(log, encoding="utf-8") as src:
            for line in src:
                if "ERROR" in line:
                    dest.write(f"{log.name}: {line}")     # line already ends with \n
                    found += 1
        print(f"{log.name}: {found} error lines")
        total += found

print(f"{total} lines written to {out}")
