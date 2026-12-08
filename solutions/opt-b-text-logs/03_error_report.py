# Exercise B.3: error report (solution)
# Run from the repository root:  python solutions/opt-b-text-logs/03_error_report.py

from collections import Counter
from datetime import datetime
from pathlib import Path

from logparse import read_events

OUTPUT = Path("output/error_report.txt")

errors = [e for e in read_events() if e["level"] == "ERROR"]
by_component = Counter(e["component"] for e in errors)
by_message = Counter(e["message"] for e in errors)

lines = [
    "ERROR REPORT",
    f"Generated: {datetime.now():%Y-%m-%d %H:%M}",
    f"Period:    {errors[0]['date']} to {errors[-1]['date']}",
    f"Total errors: {len(errors)}",
    "",
    "By component:",
]
lines += [f"  {comp:<10}{n:>4}" for comp, n in by_component.most_common()]
lines += ["", "By message:"]
lines += [f"  {n:>4}  {msg}" for msg, n in by_message.most_common()]
lines += ["", "All errors:"]
lines += [f"  {e['date']} {e['time']}  [{e['component']}] {e['message']}" for e in errors]

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
OUTPUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
print("\n".join(lines[:14]))
print(f"...\nFull report written to {OUTPUT}")
