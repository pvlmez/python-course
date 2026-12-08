# Exercise C.3: load a CSV into the database, join, and export
# Run from the repository root:  python exercises/opt-c-sqlite/03_load_and_export.py

import csv
import shutil
import sqlite3
from pathlib import Path

SOURCE_DB = Path("data/helpdesk.db")
WORK_DB = Path("output/helpdesk_work.db")      # work on a copy, keep the original clean
EXPORT = Path("output/tickets_by_department.csv")

WORK_DB.parent.mkdir(parents=True, exist_ok=True)
shutil.copy2(SOURCE_DB, WORK_DB)

con = sqlite3.connect(WORK_DB)

# 1. TODO: CREATE TABLE IF NOT EXISTS users (username TEXT PRIMARY KEY, full_name TEXT,
#                                            department TEXT, enabled INTEGER)

# 2. TODO: read data/users.csv into a list of tuples (clean the department, enabled -> 1/0)
#          then con.executemany("INSERT OR REPLACE INTO users VALUES (?, ?, ?, ?)", rows)
#          and con.commit()

# 3. TODO: query tickets per department (JOIN users ON users.username = tickets.requester)
#          columns: department, total, open, high_or_critical
#          hint: SUM(CASE WHEN t.status IN ('Open', 'In Progress') THEN 1 ELSE 0 END)

# 4. TODO: write the header (from cur.description) and rows to EXPORT with csv.writer

con.close()
