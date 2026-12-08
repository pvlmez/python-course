"""Report enabled accounts that have not logged in for N days.

Example (from the repository root):
    python exercises/opt-d-cli-scripts/stale_accounts.py data/users.csv --days 60 -v
"""

import argparse
import csv
import logging
import sys
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent     # the folder this script is in
log = logging.getLogger("stale_accounts")


def parse_args(argv=None):
    parser = argparse.ArgumentParser(description=__doc__,
                                     formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("csv_file", type=Path, help="CSV export with username, enabled, last_login columns")
    # TODO: --days       int, default 90
    # TODO: --output     Path, default HERE / "output" / "stale_accounts.csv"
    # TODO: --log-file   Path, default HERE / "output" / "stale_accounts.log"
    # TODO: --today      date as YYYY-MM-DD, default datetime.now()
    #       hint: type=lambda s: datetime.strptime(s, "%Y-%m-%d")
    # TODO: -v / --verbose   action="store_true"
    return parser.parse_args(argv)


def setup_logging(log_file, verbose=False):
    # TODO: create the log folder
    # TODO: logging.basicConfig with level DEBUG or INFO, a format with %(asctime)s,
    #       and two handlers: logging.StreamHandler() and logging.FileHandler(log_file, encoding="utf-8")
    pass


def read_users(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def find_stale(users, days, today):
    """Return enabled users with no login in more than `days` days (or never)."""
    stale = []
    # TODO: your logic from Optional exercise A.1
    #       log.debug(...) for each user, log.warning(...) for "never logged in"
    #       add "days_inactive" to each stale user dict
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

    # TODO: read the users; on FileNotFoundError log an error and return 1

    # TODO: find the stale users

    # TODO: write the report; on PermissionError log an error and return 3

    # TODO: log how many were found and where the report is
    return 0


if __name__ == "__main__":
    sys.exit(main())
