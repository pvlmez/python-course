# Exercise 06.1: rewrite loops as comprehensions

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

# 1. hostnames of prod servers
result = []
for s in servers:
    if s["env"] == "prod":
        result.append(s["hostname"])
mine = None   # TODO: one comprehension
assert mine == result, mine

# 2. hostnames in lower case
result = []
for s in servers:
    result.append(s["hostname"].lower())
mine = None   # TODO
assert mine == result, mine

# 3. total RAM of servers with more than 10 GB
total = 0
for s in servers:
    if s["ram_gb"] > 10:
        total += s["ram_gb"]
mine = None   # TODO: sum(...)
assert mine == total, mine

# 4. set of distinct environments
envs = set()
for s in servers:
    envs.add(s["env"])
mine = None   # TODO: a set comprehension
assert mine == envs, mine

# 5. is there any server with 64 GB RAM?
found = False
for s in servers:
    if s["ram_gb"] == 64:
        found = True
        break
mine = None   # TODO: any(...)
assert mine == found, mine

print("All five rewritten correctly!")
