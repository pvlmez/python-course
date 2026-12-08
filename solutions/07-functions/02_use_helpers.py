# Exercise 07.2: use your helpers (solution)
# Run from the repository root:  python solutions/07-functions/02_use_helpers.py

from helpers import bytes_to_human, disk_status, is_valid_ipv4

servers = [
    {"hostname": "PROD-WEB01", "ip": "10.30.2.227", "disk_total": 107_374_182_400, "disk_free": 11_811_160_064},
    {"hostname": "PROD-FS02", "ip": "10.10.4.158", "disk_total": 2_199_023_255_552, "disk_free": 87_960_930_222},
    {"hostname": "TEST-APP03", "ip": "10.10.6.300", "disk_total": 53_687_091_200, "disk_free": 45_634_027_520},
    {"hostname": "DEV-APP04", "ip": "10.10.1", "disk_total": 53_687_091_200, "disk_free": 38_117_834_752},
]

print(f"{'Host':<12} {'IP':<15} {'Free':>10} {'Total':>10}  Status")
for srv in servers:
    free_pct = srv["disk_free"] / srv["disk_total"] * 100
    ip = srv["ip"] if is_valid_ipv4(srv["ip"]) else "INVALID IP"
    if srv["hostname"].startswith("PROD"):               # stretch: stricter for prod
        status = disk_status(free_pct, warn=30, crit=15)
    else:
        status = disk_status(free_pct)
    print(f"{srv['hostname']:<12} {ip:<15} {bytes_to_human(srv['disk_free']):>10} "
          f"{bytes_to_human(srv['disk_total']):>10}  {status} ({free_pct:.0f}%)")
