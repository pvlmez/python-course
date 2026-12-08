# Worked example 04: dictionaries as lookup tables.
#
# Try:
#   - add 8080: "http-alt" to PORT_NAMES and run again
#   - print the ports that are in neither dictionary

PORT_NAMES = {22: "ssh", 53: "dns", 80: "http", 443: "https", 3389: "rdp"}
RISKY = {23: "telnet", 21: "ftp", 445: "smb"}

open_ports = [22, 443, 23, 8080]

known = {p: PORT_NAMES[p] for p in open_ports if p in PORT_NAMES}
risky = {p: RISKY[p] for p in open_ports if p in RISKY}

print("Known services:", known)
print("Risky services:", risky)
print("Port 3389 is", PORT_NAMES.get(3389, "unknown"))
print("Port 9999 is", PORT_NAMES.get(9999, "unknown"))
