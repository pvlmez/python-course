# Worked example 06: answering questions about a server list in one line each.
#
# Try:
#   - list the test servers sorted by disk free, lowest first
#   - build a dict of hostname -> disk status ("LOW" or "OK")

from sample_servers import SERVERS as servers

prod = [s for s in servers if s["env"] == "prod"]
ip_of = {s["hostname"]: s["ip"] for s in servers}
envs = sorted({s["env"] for s in servers})
total_ram = sum(s["ram_gb"] for s in prod)
top3 = sorted(servers, key=lambda s: s["ram_gb"], reverse=True)[:3]
needs_patch = any(s["last_patched"] < "2026-09-01" for s in servers)

print(f"{len(prod)} prod servers with {total_ram} GB RAM in total")
print("Environments:", ", ".join(envs))
print("IP of PROD-WEB01:", ip_of["PROD-WEB01"])
print("Biggest:", [s["hostname"] for s in top3])
print("Anything unpatched since September?", needs_patch)
print("Lowest disk:", min(servers, key=lambda s: s["disk_free_pct"])["hostname"])
