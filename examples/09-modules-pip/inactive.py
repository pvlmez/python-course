# Worked example 09: inactive accounts with datetime and timedelta.
#
# Try:
#   - change the threshold to 30 days
#   - print each last login as "Sat 06 Dec 2026" with strftime("%a %d %b %Y")

from datetime import datetime, timedelta

TODAY = datetime(2026, 12, 7)        # fixed for the course; use datetime.now()
cutoff = TODAY - timedelta(days=90)

last_logins = {"ujansen": "2026-12-06 14:37", "hgarcia": "2026-08-01 09:12",
               "pkhan": "2025-10-30 17:45", "rsilva": ""}

for user, text in last_logins.items():
    if not text:
        print(f"{user:<8} never logged in")
        continue
    when = datetime.strptime(text, "%Y-%m-%d %H:%M")
    flag = "INACTIVE" if when < cutoff else ""
    print(f"{user:<8} {(TODAY - when).days:>4} days ago  {flag}")
