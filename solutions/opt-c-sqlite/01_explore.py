# Exercise C.1: explore the helpdesk database (solution)
# Run from the repository root:  python solutions/opt-c-sqlite/01_explore.py

import sqlite3

con = sqlite3.connect("data/helpdesk.db")
con.row_factory = sqlite3.Row

# 1. Tickets per status
print("Tickets per status")
for row in con.execute("SELECT status, COUNT(*) AS n FROM tickets GROUP BY status ORDER BY n DESC"):
    print(f"  {row['status']:<12}{row['n']:>4}")

# 2. Open or in-progress tickets per category and priority
print("\nOpen work by category and priority")
query = """
    SELECT category, priority, COUNT(*) AS n
    FROM tickets
    WHERE status IN ('Open', 'In Progress')
    GROUP BY category, priority
    ORDER BY category, n DESC
"""
for row in con.execute(query):
    print(f"  {row['category']:<10}{row['priority']:<10}{row['n']:>4}")

# 3. Open workload per agent (JOIN)
print("\nOpen workload per agent")
query = """
    SELECT a.name, a.team, COUNT(t.ticket_id) AS open_tickets
    FROM agents a
    LEFT JOIN tickets t ON t.agent_id = a.agent_id AND t.status IN ('Open', 'In Progress')
    GROUP BY a.agent_id
    ORDER BY open_tickets DESC
"""
for row in con.execute(query):
    print(f"  {row['name']:<14}{row['team']:<16}{row['open_tickets']:>4}")

# Stretch: the 5 oldest unresolved Critical/High tickets
print("\nOldest unresolved high-priority tickets")
query = """
    SELECT ticket_id, created_at, priority, title
    FROM tickets
    WHERE status IN ('Open', 'In Progress') AND priority IN ('Critical', 'High')
    ORDER BY created_at
    LIMIT 5
"""
for row in con.execute(query):
    print(f"  #{row['ticket_id']:<4} {row['created_at']}  {row['priority']:<9} {row['title']}")

con.close()
