# Exercise 04.1: one server as a dictionary (solution)

server = {
    "hostname": "PROD-WEB01",
    "ip": "10.30.2.227",
    "os": "Windows Server 2019",
    "ram_gb": 64,
    "disk_free_pct": 11,
}

print(f"{server['hostname']} ({server['ip']})")
server["ram_gb"] = 128
server.update({"owner": "Web team", "tags": ["prod", "web"]})
print("Location:", server.get("location", "unknown"))
server["tags"].append("dmz")
removed = server.pop("disk_free_pct")
print("Removed disk_free_pct =", removed)
print(list(server.keys()))
print(list(server.values()))
print("Fields:", len(server))
