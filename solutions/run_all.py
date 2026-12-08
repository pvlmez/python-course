"""
Run every solution and report which ones pass. For instructors, before the course.

    python solutions/run_all.py

Resets the sample data first and again at the end.
"""

import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
SOL = ROOT / "solutions"

# script -> (stdin text, extra arguments)
SPECIAL = {
    "00-getting-started/hello.py": ("Sam\nService Desk\n", []),
    "00-getting-started/disk_check.py": ("PROD-WEB01\n500\n412.3\n", []),
    "01-values-variables/02_uptime.py": ("1000000\n", []),
    "01-values-variables/03_transfer_time.py": ("120\n100\n", []),
    "01-values-variables/04_subnet_size.py": ("24\n", []),
    "05-control-flow/04_password_check.py": ("short\nCorrectHorse42Battery\n", []),
    "05-control-flow/05_menu.py": ("1\n2\nweb03\n3\nprod-db02\n9\nq\n", []),
    "08-errors/03_safe_input.py": ("abc\n400\n90\ny\n", []),
    "opt-c-sqlite/02_ticket_lookup.py": ("Open\nHigh\n\n", []),
    "opt-d-cli-scripts/stale_accounts.py": ("", ["data/users.csv", "--today", "2026-12-07"]),
}
# Modules that other solutions import; they have nothing to run on their own.
HELPERS = {"run_all.py", "logparse.py", "sample_servers.py", "tools_no_guard.py", "netutils.py"}
SKIP_IF_NO_PING = {"opt-e-system/01_ping_sweep.py"}


def run(script, stdin="", args=()):
    return subprocess.run([sys.executable, str(script), *args], input=stdin, text=True,
                          capture_output=True, cwd=ROOT, timeout=120)


def main():
    run(ROOT / "data" / "make_sample_data.py")
    failures = 0
    for script in sorted(SOL.rglob("*.py")):
        rel = script.relative_to(SOL).as_posix()
        if script.name in HELPERS or "__pycache__" in script.parts:
            continue
        if rel in SKIP_IF_NO_PING and not shutil.which("ping"):
            print(f"[SKIP] {rel} (no ping command)")
            continue
        stdin, args = SPECIAL.get(rel, ("", []))
        result = run(script, stdin, args)
        ok = result.returncode == 0
        failures += not ok
        print(f"[{'PASS' if ok else 'FAIL'}] {rel}")
        if not ok:
            print("   " + (result.stderr or result.stdout).strip().replace("\n", "\n   "))
    run(ROOT / "data" / "make_sample_data.py")
    print(f"\n{'All solutions passed.' if not failures else f'{failures} failure(s).'}")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
