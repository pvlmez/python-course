# Exercise C.1: explore the helpdesk database
# Run from the repository root:  python exercises/opt-c-sqlite/01_explore.py

import sqlite3

con = sqlite3.connect("data/helpdesk.db")
con.row_factory = sqlite3.Row      # lets you use row["column_name"]

# 1. Tickets per status
print("Tickets per status")
# TODO: SELECT status, COUNT(*) ... GROUP BY ... ORDER BY ...
#       for row in con.execute(query): print(...)

# 2. Open or in-progress tickets per category and priority
print("\nOpen work by category and priority")
# TODO

# 3. Open workload per agent (JOIN agents and tickets)
print("\nOpen workload per agent")
# TODO

con.close()
