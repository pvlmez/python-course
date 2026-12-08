"""
Generate (or reset) all sample data used in the course.

Run from the repository root:

    python data/make_sample_data.py

Running it again resets everything to a known state, which is handy after
exercises that move, rename or delete files.

Needs: openpyxl  (pip install openpyxl)
"""

import csv
import os
import random
import shutil
import sqlite3
import time
from datetime import datetime, timedelta
from pathlib import Path

DATA = Path(__file__).resolve().parent
random.seed(42)  # same "random" data for everyone

FIRST = ["Anna", "Ben", "Chloe", "David", "Emma", "Farid", "Grace", "Hugo",
         "Isla", "Jonas", "Kim", "Liam", "Maya", "Noah", "Olga", "Priya",
         "Quinn", "Rosa", "Sam", "Tariq", "Uma", "Victor", "Wendy", "Yusuf"]
LAST = ["Smith", "Jansen", "Garcia", "Muller", "Rossi", "Nowak", "Khan",
        "Dubois", "Silva", "Novak", "Larsen", "Brown", "Peeters", "Costa"]
DEPTS = ["Finance", "HR", "IT", "Sales", "Operations", "Legal"]
TODAY = datetime(2026, 12, 7)


def make_users():
    rows = []
    used = set()
    while len(rows) < 60:
        first, last = random.choice(FIRST), random.choice(LAST)
        username = (first[0] + last).lower()
        if username in used:
            continue
        used.add(username)
        days_ago = random.choice([0, 1, 2, 3, 5, 8, 13, 20, 35, 60, 95, 120, 200, 400])
        last_login = (TODAY - timedelta(days=days_ago, minutes=random.randint(0, 1440)))
        rows.append({
            "username": username,
            "full_name": f"{first} {last}",
            "department": random.choice(DEPTS),
            "email": f"{first.lower()}.{last.lower()}@example.com",
            "last_login": last_login.strftime("%Y-%m-%d %H:%M"),
            "enabled": random.choice(["True"] * 6 + ["False"]),
        })
    # a couple of "dirty" rows, as in real life
    rows[5]["full_name"] = "  " + rows[5]["full_name"] + "  "
    rows[9]["department"] = rows[9]["department"].upper()
    rows[14]["last_login"] = ""  # never logged in
    with open(DATA / "users.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    return rows


def make_servers():
    rows = []
    envs = ["prod", "prod", "test", "dev"]
    oses = ["Windows Server 2022", "Windows Server 2019", "Ubuntu 22.04", "Ubuntu 24.04", "RHEL 9"]
    for i in range(1, 31):
        env = random.choice(envs)
        rows.append({
            "hostname": f"{env.upper()}-{random.choice(['WEB', 'DB', 'APP', 'FS'])}{i:02d}",
            "ip": f"10.{random.choice([10, 20, 30])}.{random.randint(1, 9)}.{random.randint(10, 250)}",
            "os": random.choice(oses),
            "environment": env,
            "cpu_cores": random.choice([2, 4, 8, 16]),
            "ram_gb": random.choice([4, 8, 16, 32, 64]),
            "disk_free_pct": random.randint(3, 85),
            "last_patched": (TODAY - timedelta(days=random.randint(1, 180))).strftime("%Y-%m-%d"),
        })
    with open(DATA / "servers.csv", "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    return rows


def make_logs(users):
    log_dir = DATA / "logs"
    shutil.rmtree(log_dir, ignore_errors=True)
    log_dir.mkdir()
    components = ["auth", "web", "db", "backup", "mail"]
    bad_ips = ["203.0.113.45", "198.51.100.7", "203.0.113.99"]
    for day in range(1, 6):
        date = datetime(2026, 11, day + 1)
        t = date.replace(hour=6)
        lines = []
        for _ in range(random.randint(180, 260)):
            t += timedelta(seconds=random.randint(5, 240))
            comp = random.choice(components)
            user = random.choice(users)["username"]
            ip = f"10.10.{random.randint(1, 9)}.{random.randint(10, 250)}"
            roll = random.random()
            if comp == "auth" and roll < 0.25:
                ip = random.choice(bad_ips) if random.random() < 0.7 else ip
                lvl, msg = "WARNING", f"Failed login for user {user} from {ip}"
            elif comp == "auth":
                lvl, msg = "INFO", f"User {user} logged in from {ip}"
            elif roll < 0.06:
                lvl, msg = "ERROR", random.choice([
                    "Connection timed out after 30s",
                    "Disk quota exceeded on /var/data",
                    "Unhandled exception in request handler",
                    "Backup job failed: target not reachable",
                ])
            elif roll < 0.15:
                lvl, msg = "WARNING", random.choice([
                    "Response time above threshold (2.4s)",
                    "Retrying operation (attempt 2 of 3)",
                    "Certificate expires in 14 days",
                ])
            else:
                lvl, msg = "INFO", random.choice([
                    "Request completed in 120ms",
                    "Health check OK",
                    "Job finished successfully",
                    "Cache refreshed",
                ])
            lines.append(f"{t:%Y-%m-%d %H:%M:%S} {lvl:<7} [{comp}] {msg}")
        (log_dir / f"app-{date:%Y-%m-%d}.log").write_text("\n".join(lines) + "\n", encoding="utf-8")


def make_excel():
    from openpyxl import Workbook
    from openpyxl.styles import Font

    wb = Workbook()
    ws = wb.active
    ws.title = "Laptops"
    header = ["Asset Tag", "Model", "Assigned To", "Department", "Purchase Date", "Price EUR", "Warranty Years"]
    ws.append(header)
    models = [("Lenovo T14", 1150), ("Dell Latitude 5440", 1080), ("HP EliteBook 840", 1240), ("Surface Laptop 5", 1390)]
    for i in range(1, 46):
        model, price = random.choice(models)
        bought = TODAY - timedelta(days=random.randint(30, 1700))
        ws.append([f"LT-{i:04d}", model, f"{random.choice(FIRST)} {random.choice(LAST)}",
                   random.choice(DEPTS), bought.date(), price + random.randint(-60, 60), random.choice([3, 3, 4, 5])])
    for cell in ws[1]:
        cell.font = Font(bold=True)
    ws2 = wb.create_sheet("Monitors")
    ws2.append(["Asset Tag", "Model", "Department", "Price EUR"])
    for i in range(1, 21):
        ws2.append([f"MN-{i:04d}", random.choice(["Dell P2723", "LG 27UP850", "HP E24"]), random.choice(DEPTS), random.randint(180, 420)])
    for cell in ws2[1]:
        cell.font = Font(bold=True)
    wb.save(DATA / "inventory.xlsx")


def make_database(users):
    db_path = DATA / "helpdesk.db"
    db_path.unlink(missing_ok=True)
    con = sqlite3.connect(db_path)
    cur = con.cursor()
    cur.executescript("""
        CREATE TABLE agents (
            agent_id   INTEGER PRIMARY KEY,
            name       TEXT NOT NULL,
            team       TEXT NOT NULL
        );
        CREATE TABLE tickets (
            ticket_id   INTEGER PRIMARY KEY,
            created_at  TEXT NOT NULL,
            requester   TEXT NOT NULL,
            category    TEXT NOT NULL,
            priority    TEXT NOT NULL,
            status      TEXT NOT NULL,
            agent_id    INTEGER REFERENCES agents(agent_id),
            title       TEXT NOT NULL
        );
    """)
    agents = [(1, "Alex Chen", "Service Desk"), (2, "Bea Novak", "Service Desk"),
              (3, "Carl Jensen", "Infrastructure"), (4, "Dana Ortiz", "Infrastructure"),
              (5, "Eli Rossi", "Applications")]
    cur.executemany("INSERT INTO agents VALUES (?, ?, ?)", agents)
    titles = {
        "Password": ["Password reset", "Account locked out", "MFA device lost"],
        "Hardware": ["Laptop will not boot", "Docking station not working", "Monitor flickers"],
        "Software": ["Excel crashes on open", "Install request: Notepad++", "VPN client error"],
        "Network": ["Wi-Fi drops in meeting room", "Cannot reach file share", "Slow internet"],
        "Access": ["Need access to Finance share", "New starter account", "Leaver account removal"],
    }
    rows = []
    for tid in range(1, 201):
        cat = random.choice(list(titles))
        created = TODAY - timedelta(days=random.randint(0, 90), minutes=random.randint(0, 600))
        status = random.choices(["Open", "In Progress", "Resolved", "Closed"], [2, 2, 3, 5])[0]
        rows.append((tid, created.strftime("%Y-%m-%d %H:%M"), random.choice(users)["username"], cat,
                     random.choices(["Low", "Medium", "High", "Critical"], [4, 4, 2, 1])[0],
                     status, random.choice(agents)[0], random.choice(titles[cat])))
    cur.executemany("INSERT INTO tickets VALUES (?, ?, ?, ?, ?, ?, ?, ?)", rows)
    con.commit()
    con.close()


def make_messy_folder():
    folder = DATA / "messy_downloads"
    shutil.rmtree(folder, ignore_errors=True)
    folder.mkdir()
    names = ["invoice_march", "Q3 report", "team photo", "setup", "notes", "budget 2026",
             "screenshot 1", "screenshot 2", "server-list", "driver_update", "minutes",
             "logo", "backup_config", "presentation", "readme", "export"]
    exts = [".pdf", ".docx", ".xlsx", ".png", ".jpg", ".txt", ".csv", ".zip", ".exe", ".pptx", ".msi"]
    for name in names:
        for _ in range(random.randint(1, 2)):
            ext = random.choice(exts)
            path = folder / f"{name}{ext}"
            path.write_bytes(b"x" * random.randint(200, 50_000))
    (folder / "no_extension_file").write_text("mystery\n")
    # Give the files different "last modified" times, from today to about a year ago.
    ages = random.Random(7)
    now = time.time()
    for path in sorted(folder.iterdir()):
        days_old = ages.choice([0, 1, 3, 10, 25, 45, 90, 120, 200, 380])
        stamp = now - days_old * 86400
        os.utime(path, (stamp, stamp))


def main():
    users = make_users()
    make_servers()
    make_logs(users)
    make_excel()
    make_database(users)
    make_messy_folder()
    print(f"Sample data written to {DATA}")


if __name__ == "__main__":
    main()
