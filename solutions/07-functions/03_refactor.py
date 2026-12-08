# Exercise 07.3: refactor repeated code into a function (solution)


def disk_line(host, total_gb, used_gb, low_pct=20):
    """Return one formatted report line for a disk."""
    free_gb = total_gb - used_gb
    free_pct = free_gb / total_gb * 100
    status = "LOW" if free_pct < low_pct else "OK"
    return f"{host:<12} {free_gb:>8.1f} GB free ({free_pct:4.1f}%) {status}"


disks = [("PROD-WEB01", 500, 412.3), ("PROD-DB02", 2048, 843.75), ("TEST-APP03", 50, 47.9)]
total_free = 0
for host, total, used in disks:
    print(disk_line(host, total, used))
    total_free += total - used
print(f"{'TOTAL':<12} {total_free:>8.1f} GB free")
