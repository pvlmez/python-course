"""Report enabled accounts that have not logged in for N days.

Example (from the repository root):
    python solutions/opt-d-cli-scripts/stale_accounts.py data/users.csv --days 60 -v
"""

import argparse
import csv
import logging
import sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
log = logging.getLogger("stale_accounts")


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("csv_file", type=Path, help="CSV export with username, enabled, last_login columns")
    parser.add_argument("--days", type=int, default=90, help="inactivity threshold in days (default: 90)")
    parser.add_argument("--output", type=Path, default=HERE / "output" / "stale_accounts.csv",
                        help="where to write the report (default: output/ next to this script)")
    parser.add_argument("--log-file", type=Path, default=HERE / "output" / "stale_accounts.log",
                        help="log file (default: output/ next to this script)")
    parser.add_argument("--today", type=lambda s: datetime.strptime(s, "%Y-%m-%d"),
                        default=datetime.now(), help="pretend today is YYYY-MM-DD (for testing)")
    parser.add_argument("-v", "--verbose", action="store_true", help="show debug messages")
    return parser.parse_args(argv)


def setup_logging(log_file, verbose=False):
    log_file.parent.mkdir(parents=True, exist_ok=True)
    logging.basicConfig(
        level=logging.DEBUG if verbose else logging.INFO,
        format="%(asctime)s %(levelname)-8s %(message)s",
        handlers=[logging.StreamHandler(), logging.FileHandler(log_file, encoding="utf-8")],
    )


def read_users(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def find_stale(users, days, today):
    stale = []
    for i, u in enumerate(users, start=2):          # row 1 is the header
        if u.get("enabled") != "True":
            continue
        if not u.get("last_login"):
            log.warning("Row %d: %s has never logged in", i, u["username"])
            stale.append({**u, "days_inactive": ""})
            continue
        try:
            last = datetime.strptime(u["last_login"], "%Y-%m-%d %H:%M")
        except ValueError:
            log.warning("Row %d: cannot read last_login %r, skipped", i, u["last_login"])
            continue
        inactive = (today - last).days
        log.debug("%s inactive for %d days", u["username"], inactive)
        if inactive > days:
            stale.append({**u, "days_inactive": inactive})
    return stale


def write_report(rows, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    fields = ["username", "full_name", "department", "last_login", "days_inactive"]
    with open(path, "w", newline="", encoding="utf-8-sig") as f:
        writer = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
        writer.writeheader()
        writer.writerows(rows)


def main(argv=None):
    args = parse_args(argv)
    setup_logging(args.log_file, args.verbose)
    log.info("Checking %s for accounts inactive more than %d days", args.csv_file, args.days)

    try:
        users = read_users(args.csv_file)
    except FileNotFoundError:
        log.error("File not found: %s", args.csv_file)
        return 1
    except Exception:
        log.exception("Could not read %s", args.csv_file)
        return 2

    log.debug("Read %d users", len(users))
    stale = find_stale(users, args.days, args.today)

    try:
        write_report(stale, args.output)
    except PermissionError:
        log.error("Cannot write %s. Is it open in Excel?", args.output)
        return 3

    log.info("Found %d stale account(s), report written to %s", len(stale), args.output)
    return 0


if __name__ == "__main__":
    sys.exit(main())
