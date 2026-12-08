# Exercise 06.3: lookup dicts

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

ip_of = None        # TODO 1: hostname -> ip
host_of = None      # TODO 2: ip -> hostname
disk_flag = None    # TODO 3: hostname -> "LOW" / "OK"
env_count = None    # TODO 4: env -> number of servers

print(ip_of)
print(host_of)
print(disk_flag)
print(env_count)
