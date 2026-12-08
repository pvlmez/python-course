# Exercise 07.1: helper functions (solution)


def bytes_to_human(num_bytes):
    """Turn a byte count into text like '4.2 MB' (1 KB = 1024 bytes)."""
    size = float(num_bytes)
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if size < 1024:
            return f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} PB"


def disk_status(free_pct, warn=25, crit=10):
    """Return 'OK', 'WARNING' or 'CRITICAL' for a free-space percentage."""
    if free_pct < crit:
        return "CRITICAL"
    if free_pct < warn:
        return "WARNING"
    return "OK"


def is_valid_ipv4(text):
    """True if text looks like an IPv4 address such as '10.0.0.1'."""
    parts = text.split(".")
    if len(parts) != 4:
        return False
    for part in parts:
        if not part.isdigit() or int(part) > 255:
            return False
    return True


if __name__ == "__main__":
    assert bytes_to_human(500) == "500.0 B"
    assert bytes_to_human(2048) == "2.0 KB"
    assert bytes_to_human(5 * 1024 ** 3) == "5.0 GB"
    assert disk_status(5) == "CRITICAL"
    assert disk_status(20) == "WARNING"
    assert disk_status(20, warn=15) == "OK"
    assert is_valid_ipv4("10.0.0.1")
    assert is_valid_ipv4("255.255.255.255")
    assert not is_valid_ipv4("256.1.1.1")
    assert not is_valid_ipv4("10.0.0")
    assert not is_valid_ipv4("10.0.0.x")
    assert not is_valid_ipv4("")
    print("All helper tests passed.")
