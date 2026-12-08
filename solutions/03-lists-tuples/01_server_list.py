# Exercise 03.1: a list of servers (solution)

servers = ["PROD-WEB01", "PROD-DB02", "TEST-APP03", "DEV-FS04", "PROD-APP05"]

print("Count:", len(servers))
print("First:", servers[0], "Last:", servers[-1])
servers.extend(["TEST-WEB06", "PROD-FS07"])
servers.remove("DEV-FS04")
print("PROD-DB02 present:", "PROD-DB02" in servers)
print("A to Z:", sorted(servers))
print("Z to A:", sorted(servers, reverse=True))
print("First three:", sorted(servers)[:3])
last = servers.pop()
print("Popped:", last)

# Stretch
print(", ".join(sorted(servers)))
