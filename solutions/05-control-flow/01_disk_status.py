# Exercise 05.1: disk status for every server (solution)

servers = [
    {"hostname": "PROD-WEB01", "env": "prod", "ram_gb": 64, "disk_free_pct": 11, "patched": "2026-06-17"},
    {"hostname": "PROD-FS02", "env": "prod", "ram_gb": 64, "disk_free_pct": 4, "patched": "2026-08-21"},
    {"hostname": "TEST-APP03", "env": "test", "ram_gb": 8, "disk_free_pct": 85, "patched": "2026-09-21"},
    {"hostname": "DEV-APP04", "env": "dev", "ram_gb": 4, "disk_free_pct": 71, "patched": "2026-10-13"},
    {"hostname": "TEST-DB05", "env": "test", "ram_gb": 16, "disk_free_pct": 23, "patched": "2026-08-16"},
    {"hostname": "TEST-WEB06", "env": "test", "ram_gb": 16, "disk_free_pct": 9, "patched": "2026-11-09"},
    {"hostname": "PROD-APP07", "env": "prod", "ram_gb": 32, "disk_free_pct": 67, "patched": "2026-08-03"},
    {"hostname": "DEV-WEB08", "env": "dev", "ram_gb": 4, "disk_free_pct": 45, "patched": "2026-11-03"},
]

critical = []
counts = {"OK": 0, "WARNING": 0, "CRITICAL": 0}

for srv in servers:
    free = srv["disk_free_pct"]
    if free < 10:
        status = "CRITICAL"
        critical.append(srv["hostname"])
    elif free < 25:
        status = "WARNING"
    else:
        status = "OK"
    counts[status] += 1
    print(f"{srv['hostname']:<12} {free:>3}%  {status}")

print(f"{len(critical)} critical: {', '.join(critical)}")

# Stretch
print(counts)
print("Not OK:")
for srv in servers:
    if srv["disk_free_pct"] >= 25:
        continue
    print("  ", srv["hostname"])
