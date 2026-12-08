# Optional exercise C: Databases with sqlite3

**Suggested time: 45 minutes**

The database is `data/helpdesk.db` with two tables:

```sql
agents  (agent_id, name, team)
tickets (ticket_id, created_at, requester, category, priority, status, agent_id, title)
```

Want to browse it visually? The VS Code extension **SQLite Viewer** (by Florian Klampfer)
opens `.db` files in a tab. Optional.

## 01_explore.py
Write and run three queries, printing the results in neat columns:
1. Number of tickets per status, most first
2. Open or In Progress tickets per category and priority
3. Open workload per agent: join `agents` to `tickets` (agent name, team, count)

**Stretch:** the 5 oldest unresolved tickets with priority High or Critical.

## 02_ticket_lookup.py
Write `find_tickets(con, status, priority=None)` that returns matching tickets, newest
first, using `?` placeholders (never f-strings!). Then loop: ask for a status and an optional
priority, and print up to 10 results. A blank status quits.

**Stretch:** call `find_tickets` with the status `Open' OR '1'='1` and show that it
safely returns 0 rows.

## 03_load_and_export.py
1. Copy `data/helpdesk.db` to `output/helpdesk_work.db` (`shutil.copy2`) and connect to the copy.
2. Create a `users` table and load `data/users.csv` into it with `executemany`.
   Clean the department names on the way in (like Optional exercise A.2).
3. Join `tickets.requester` to `users.username` and count tickets per department: total,
   open (Open or In Progress), and High or Critical.
4. Export the result to `output/tickets_by_department.csv`, with a header row from
   `cur.description`.

**Stretch:** how many open tickets were raised by **disabled** accounts?
