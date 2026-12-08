# Exercise 07.2: use your helpers
# Run from the repository root:  python exercises/07-functions/02_use_helpers.py

# TODO: import bytes_to_human, disk_status and is_valid_ipv4 from helpers

servers = [
    {"hostname": "PROD-WEB01", "ip": "10.30.2.227", "disk_total": 107_374_182_400, "disk_free": 11_811_160_064},
    {"hostname": "PROD-FS02", "ip": "10.10.4.158", "disk_total": 2_199_023_255_552, "disk_free": 87_960_930_222},
    {"hostname": "TEST-APP03", "ip": "10.10.6.300", "disk_total": 53_687_091_200, "disk_free": 45_634_027_520},
    {"hostname": "DEV-APP04", "ip": "10.10.1", "disk_total": 53_687_091_200, "disk_free": 38_117_834_752},
]

# TODO: print a header, then one line per server:
#       hostname, IP (or "INVALID IP"), free, total, status (free %)
