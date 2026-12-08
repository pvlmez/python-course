# Exercise E.1: ping sweep (solution)
# Run from the repository root:  python solutions/opt-e-system/01_ping_sweep.py

import platform
import subprocess
from concurrent.futures import ThreadPoolExecutor

HOSTS = ["127.0.0.1", "localhost", "8.8.8.8", "192.0.2.1", "no-such-host.invalid"]

# Windows ping uses -n for count and -w for timeout in milliseconds.
# (Linux and macOS use -c and -W; this lets the script run anywhere.)
if platform.system() == "Windows":
    PING = ["ping", "-n", "1", "-w", "1000"]
else:
    PING = ["ping", "-c", "1", "-W", "1"]


def is_up(host):
    """True if the host answers one ping."""
    try:
        result = subprocess.run(PING + [host], capture_output=True, text=True, timeout=5)
    except subprocess.TimeoutExpired:
        return False
    except FileNotFoundError:
        raise SystemExit("The 'ping' command was not found on this machine.")
    # On Windows, "Destination host unreachable" can still return 0,
    # so also check for a real reply ("TTL=" appears in every successful reply).
    return result.returncode == 0 and "ttl=" in result.stdout.lower()


if __name__ == "__main__":
    up = []
    for host in HOSTS:
        status = is_up(host)
        print(f"{host:<22}{'UP' if status else 'DOWN'}")
        if status:
            up.append(host)
    print(f"\n{len(up)} of {len(HOSTS)} hosts responded")

    # Stretch: ping all hosts at the same time
    with ThreadPoolExecutor(max_workers=10) as pool:
        results = dict(zip(HOSTS, pool.map(is_up, HOSTS)))
    print("Parallel run:", results)
