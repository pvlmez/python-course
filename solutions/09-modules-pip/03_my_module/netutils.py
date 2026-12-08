"""Small network helpers used by report.py."""


def ip_to_int(ip):
    """Turn "10.0.1.5" into one whole number, so addresses can be compared."""
    a, b, c, d = [int(part) for part in ip.split(".")]
    return a * 256 ** 3 + b * 256 ** 2 + c * 256 + d


def same_subnet(ip1, ip2, prefix=24):
    """True if two addresses share the first `prefix` bits."""
    shift = 32 - prefix
    return ip_to_int(ip1) >> shift == ip_to_int(ip2) >> shift
