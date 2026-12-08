# Exercise 06.5: health checks

servers = [
    {"hostname": "PROD-WEB01", "ip": "10.30.2.227", "env": "prod", "ram_gb": 64, "disk_free_pct": 11, "patched": "2026-06-17"},
    {"hostname": "PROD-FS02", "ip": "10.10.4.158", "env": "prod", "ram_gb": 64, "disk_free_pct": 4, "patched": "2026-08-21"},
    {"hostname": "TEST-APP03", "ip": "10.10.6.71", "env": "test", "ram_gb": 8, "disk_free_pct": 85, "patched": "2026-09-21"},
    {"hostname": "DEV-APP04", "ip": "10.10.1.127", "env": "dev", "ram_gb": 4, "disk_free_pct": 71, "patched": "2026-10-13"},
    {"hostname": "TEST-DB05", "ip": "10.20.2.235", "env": "test", "ram_gb": 16, "disk_free_pct": 23, "patched": "2026-08-16"},
    {"hostname": "TEST-WEB06", "ip": "10.30.9.86", "env": "test", "ram_gb": 16, "disk_free_pct": 9, "patched": "2026-11-09"},
    {"hostname": "PROD-APP07", "ip": "10.20.4.193", "env": "prod", "ram_gb": 32, "disk_free_pct": 67, "patched": "2026-08-03"},
    {"hostname": "DEV-WEB08", "ip": "10.10.7.222", "env": "dev", "ram_gb": 4, "disk_free_pct": 45, "patched": "2026-11-03"},
]

# TODO 1: any server below 5% free?
# TODO 2: all patched on or after "2026-06-01"?
# TODO 3: every IP starts with "10."?
# TODO 4: total RAM of test servers
# TODO 5: longest hostname
# TODO 6: every hostname upper case?
