# Worked example 10: copy every ERROR line from all logs into one file.
# Run from the repository root:  python examples/10-files/merge_errors.py
#
# Try:
#   - also count errors per file and print a summary
#   - write WARNING lines to a second file at the same time

from pathlib import Path

out_path = Path("output/all_errors.txt")
out_path.parent.mkdir(exist_ok=True)

total = 0
with open(out_path, "w", encoding="utf-8") as out:
    for log in sorted(Path("data/logs").glob("*.log")):
        with open(log, encoding="utf-8") as f:
            for line in f:
                if " ERROR " in line:
                    out.write(f"{log.name}: {line}")
                    total += 1

print(f"{total} error lines written to {out_path}")
