# Worked example 05: classify every server and count the results.
#
# Try:
#   - only print servers that are not OK (hint: continue)
#   - use a stricter threshold for prod servers

from sample_servers import SERVERS

WARN, CRIT = 25, 10
counts = {"OK": 0, "WARNING": 0, "CRITICAL": 0}

for srv in SERVERS:
    free = srv["disk_free_pct"]
    if free < CRIT:
        status = "CRITICAL"
    elif free < WARN:
        status = "WARNING"
    else:
        status = "OK"
    counts[status] += 1
    print(f"{srv['hostname']:<12} {free:>3}%  {status}")

print(counts)

# Group hostnames by environment
by_env = {}
for srv in SERVERS:
    by_env.setdefault(srv["env"], []).append(srv["hostname"])

for env, hosts in sorted(by_env.items()):
    print(f"{env}: {', '.join(hosts)}")
