"""
Pre-course setup check. Run from the repository root:

    python setup/check_setup.py

Every line should say OK. Send the output to your trainer if anything says FAIL.
"""

import platform
import sqlite3
import sys
from pathlib import Path

ok = True


def report(label, passed, detail=""):
    global ok
    ok = ok and passed
    print(f"[{'OK' if passed else 'FAIL'}] {label} {detail}")


report("Python 3.11 or newer", sys.version_info >= (3, 11), f"(found {platform.python_version()})")
in_venv = sys.prefix != sys.base_prefix
print(f"[INFO] Virtual environment: {'yes' if in_venv else 'no (fine, we set one up together in module 00)'}")
report("sqlite3 available", True, f"(SQLite {sqlite3.sqlite_version})")

try:
    import openpyxl
    report("openpyxl installed", True, f"({openpyxl.__version__})")
except ImportError:
    report("openpyxl installed", False, "-> run: python -m pip install -r requirements.txt")

root = Path.cwd()
report("Running from the repository root", (root / "data" / "make_sample_data.py").exists(),
       f"(current folder: {root})")
report("Sample data present", (root / "data" / "users.csv").exists(),
       "" if (root / "data" / "users.csv").exists() else "-> run: python data/make_sample_data.py")

print()
print("All good, see you in class!" if ok else "Something needs fixing, see the FAIL lines above.")
