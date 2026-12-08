# Exercise 06.4: sorting (solution)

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

print([s["hostname"] for s in sorted(servers, key=lambda s: s["ram_gb"], reverse=True)])

for s in sorted(servers, key=lambda s: (s["env"], s["hostname"])):
    print(s["env"], s["hostname"])

print([s["hostname"] for s in sorted(servers, key=lambda s: s["disk_free_pct"])[:3]])

print("Most RAM:", max(servers, key=lambda s: s["ram_gb"])["hostname"])
print("Least RAM:", min(servers, key=lambda s: s["ram_gb"])["hostname"])

names = ["web01", "DB02", "App03"]
print(sorted(names, key=str.lower))

# Stretch: env A to Z, then RAM high to low (minus flips the number order)
for s in sorted(servers, key=lambda s: (s["env"], -s["ram_gb"])):
    print(s["env"], s["ram_gb"], s["hostname"])
