# Exercise C.2: ticket lookup with parameters
# Run from the repository root:  python exercises/opt-c-sqlite/02_ticket_lookup.py

import sqlite3


def find_tickets(con, status, priority=None):
    """Return tickets with the given status, and optionally priority."""
    sql = "SELECT ticket_id, created_at, priority, status, title FROM tickets WHERE status = ?"
    params = [status]
    # TODO: if a priority was given, add " AND priority = ?" to sql and priority to params
    # TODO: add an ORDER BY so the newest tickets come first
    return con.execute(sql, params).fetchall()


def main():
    con = sqlite3.connect("data/helpdesk.db")
    con.row_factory = sqlite3.Row

    # TODO: print the distinct statuses so the user knows what to type

    # TODO: loop:
    #   ask for a status (blank = stop)
    #   ask for a priority (blank = any -> None)
    #   print how many tickets, then the first 10

    con.close()


if __name__ == "__main__":
    main()
