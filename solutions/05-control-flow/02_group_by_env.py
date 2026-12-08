# Exercise 05.2: per-environment summary (solution)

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

count_by_env = {}
ram_by_env = {}
hosts_by_env = {}
disk_by_env = {}      # stretch

for srv in servers:
    env = srv["env"]
    count_by_env[env] = count_by_env.get(env, 0) + 1
    ram_by_env[env] = ram_by_env.get(env, 0) + srv["ram_gb"]
    hosts_by_env.setdefault(env, []).append(srv["hostname"])
    disk_by_env.setdefault(env, []).append(srv["disk_free_pct"])

print(f"{'env':<6}{'servers':>7}{'ram_gb':>8}  hosts")
for env in sorted(count_by_env):
    print(f"{env:<6}{count_by_env[env]:>7}{ram_by_env[env]:>8}  {', '.join(hosts_by_env[env])}")

for env, values in sorted(disk_by_env.items()):
    print(f"{env}: average disk free {sum(values) / len(values):.1f}%")
