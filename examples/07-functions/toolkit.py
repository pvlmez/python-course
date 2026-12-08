# Worked example 07: small, well-named functions make the main code readable.
#
# Try:
#   - add a function disk_status(free_pct, warn=25, crit=10) and a Status column
#   - add asserts for an IP with 5 parts and for "1.2.3.-4"


def bytes_to_human(num_bytes: float) -> str:
    """Turn a byte count into text like '4.2 MB'."""
    size = float(num_bytes)
    for unit in ["B", "KB", "MB", "GB", "TB"]:
        if size < 1024:
            return f"{size:.1f} {unit}"
        size /= 1024
    return f"{size:.1f} PB"


def is_valid_ipv4(text: str) -> bool:
    """True if text looks like an IPv4 address such as '10.0.0.1'."""
    parts = text.split(".")
    if len(parts) != 4:
        return False
    return all(p.isdigit() and int(p) <= 255 for p in parts)


def main():
    servers = [("PROD-WEB01", "10.30.2.227", 11_811_160_064),
               ("TEST-APP03", "10.10.6.300", 45_634_027_520)]

    for host, ip, free_bytes in servers:
        ip_text = ip if is_valid_ipv4(ip) else "INVALID"
        print(f"{host:<12}{ip_text:<14}{bytes_to_human(free_bytes):>10}")


if __name__ == "__main__":
    assert bytes_to_human(2048) == "2.0 KB"
    assert is_valid_ipv4("10.0.0.1")
    assert not is_valid_ipv4("256.1.1.1")
    main()
