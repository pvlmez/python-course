# Exercise E.1: ping sweep
# Run from the repository root:  python exercises/opt-e-system/01_ping_sweep.py

import subprocess

HOSTS = ["127.0.0.1", "localhost", "8.8.8.8", "192.0.2.1", "no-such-host.invalid"]


def is_up(host):
    """True if the host answers one ping."""
    # TODO: run ["ping", "-n", "1", "-w", "1000", host] with subprocess.run
    #       capture_output=True, text=True, timeout=5
    # TODO: return True only if returncode is 0 AND "ttl=" is in result.stdout.lower()
    # TODO: return False on subprocess.TimeoutExpired
    pass


if __name__ == "__main__":
    # TODO: print UP / DOWN for each host, then "N of M hosts responded"
    pass
