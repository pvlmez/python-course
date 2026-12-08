---
marp: true
theme: default
paginate: true
header: "Python for IT Automation"
footer: "Optional C: Databases with sqlite3"
style: |
  section { font-size: 26px; }
  section.lead h1 { font-size: 56px; }
  code { background: #f3f3f3; }
  table { font-size: 22px; }
  img { display: block; margin: 0 auto; }
  section.compact { font-size: 22px; }
  section.compact pre { font-size: 17px; }
  blockquote { font-size: 22px; }
---

<!-- _class: lead -->
<!-- _paginate: false -->

# Optional module C
## Databases with sqlite3

Running SQL from Python

---

# SQLite

- A full SQL database in a single file (`data/helpdesk.db`)
- Built into Python: `import sqlite3`, nothing to install
- Standard SQL: `SELECT`, `JOIN`, `GROUP BY`, `INSERT`, `UPDATE`

Our database:

```sql
agents  (agent_id, name, team)
tickets (ticket_id, created_at, requester, category,
         priority, status, agent_id, title)
```

---

# Connect, query, close

```python
import sqlite3

con = sqlite3.connect("data/helpdesk.db")
cur = con.cursor()

cur.execute("SELECT status, COUNT(*) FROM tickets GROUP BY status")
for status, count in cur.fetchall():
    print(f"{status:<12} {count}")

con.close()
```

Each row comes back as a tuple: `('Open', 36)`.

---

# Rows as dicts

```python
con = sqlite3.connect("data/helpdesk.db")
con.row_factory = sqlite3.Row        # rows behave like dicts

for row in con.execute("SELECT * FROM tickets LIMIT 3"):
    print(row["ticket_id"], row["title"])
```

`con.execute(...)` is a shortcut that creates the cursor for you.

---

# Parameters: never build SQL with f-strings

```python
status = input("Status: ")

# NO: SQL injection, and breaks on names like O'Brien
con.execute(f"SELECT * FROM tickets WHERE status = '{status}'")

# YES: placeholders
con.execute("SELECT * FROM tickets WHERE status = ?", (status,))
con.execute("SELECT * FROM tickets WHERE status = ? AND priority = ?",
            ("Open", "High"))
```

Note `(status,)`: a tuple with one item needs the trailing comma.

The database receives the SQL and the values separately.

---

# How placeholders protect you

![w:1000](img/sql-params.svg)

---

# Writing data and transactions

```python
with sqlite3.connect("data/helpdesk.db") as con:
    con.execute(
        "UPDATE tickets SET status = ? WHERE ticket_id = ?",
        ("Closed", 42),
    )
    # committed automatically at the end of the with block,
    # rolled back if an error happens
```

Without `with`, call `con.commit()` yourself, or changes are lost.

Note: `with` commits but does **not** close the connection. Call `con.close()` when done.

---

# Inserting many rows

```python
rows = [
    ("Alex", "Service Desk"),
    ("Bo",   "Infrastructure"),
]
con.executemany("INSERT INTO agents (name, team) VALUES (?, ?)", rows)
con.commit()
```

Fast, safe, and the natural way to load a CSV into a table.

---

# CSV to database

```python
import csv, sqlite3

con = sqlite3.connect("output/users.db")
con.execute("""CREATE TABLE IF NOT EXISTS users (
                 username TEXT PRIMARY KEY, department TEXT, last_login TEXT)""")

with open("data/users.csv", newline="", encoding="utf-8") as f:
    rows = [(r["username"], r["department"].strip().title(), r["last_login"])
            for r in csv.DictReader(f)]

con.executemany("INSERT OR REPLACE INTO users VALUES (?, ?, ?)", rows)
con.commit()
con.close()
```

---

# Database to CSV

```python
cur = con.execute("""
    SELECT a.name, COUNT(*) AS open_tickets
    FROM tickets t JOIN agents a ON a.agent_id = t.agent_id
    WHERE t.status IN ('Open', 'In Progress')
    GROUP BY a.name ORDER BY open_tickets DESC
""")
headers = [col[0] for col in cur.description]

with open("output/workload.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.writer(f)
    writer.writerow(headers)
    writer.writerows(cur)
```

`cur.description` gives the column names.

---

# Other databases

Same pattern, different driver:

| Database | Package | Connect |
|---|---|---|
| SQL Server | `pyodbc` | `pyodbc.connect("DRIVER={ODBC Driver 18 for SQL Server};SERVER=...;DATABASE=...;Trusted_Connection=yes;")` |
| PostgreSQL | `psycopg` | `psycopg.connect("host=... dbname=...")` |
| MySQL | `mysql-connector-python` | `mysql.connector.connect(...)` |
| Oracle | `oracledb` | `oracledb.connect(...)` |

`execute`, `fetchall`, `commit` all work the same. Placeholders may be `?` or `%s`.

---

# Exercise C

Folder: `exercises/opt-c-sqlite/`

| File | Task |
|---|---|
| `01_explore.py` | Run queries and print results neatly |
| `02_ticket_lookup.py` | Look up tickets by status and priority with parameters |
| `03_load_and_export.py` | Load `users.csv` into a table, join to tickets, export to CSV |

**Suggested time: 45 minutes**
