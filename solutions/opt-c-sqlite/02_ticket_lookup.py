# Exercise C.2: ticket lookup with parameters (solution)
# Run from the repository root:  python solutions/opt-c-sqlite/02_ticket_lookup.py

import sqlite3


def find_tickets(con, status, priority=None):
    """Return tickets with the given status, and optionally priority."""
    sql = "SELECT ticket_id, created_at, priority, status, title FROM tickets WHERE status = ?"
    params = [status]
    if priority:
        sql += " AND priority = ?"
        params.append(priority)
    sql += " ORDER BY created_at DESC"
    return con.execute(sql, params).fetchall()


def main():
    con = sqlite3.connect("data/helpdesk.db")
    con.row_factory = sqlite3.Row

    statuses = [r[0] for r in con.execute("SELECT DISTINCT status FROM tickets ORDER BY 1")]
    print("Statuses:", ", ".join(statuses))

    while True:
        status = input("\nStatus (blank to quit): ").strip()
        if not status:
            break
        priority = input("Priority (blank for any): ").strip() or None
        rows = find_tickets(con, status, priority)
        print(f"{len(rows)} ticket(s)")
        for r in rows[:10]:
            print(f"  #{r['ticket_id']:<4} {r['created_at']}  {r['priority']:<9} {r['title']}")
        if len(rows) > 10:
            print(f"  ... and {len(rows) - 10} more")

    # Stretch: show that injection does nothing harmful with parameters
    evil = "Open' OR '1'='1"
    print(f"\nSearching for status {evil!r} returns {len(find_tickets(con, evil))} rows (safe!)")
    con.close()


if __name__ == "__main__":
    main()
