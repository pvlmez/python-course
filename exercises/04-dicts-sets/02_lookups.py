# Exercise 04.2: lookup tables

# Part A
PORT_NAMES = {22: "ssh", 53: "dns", 80: "http", 443: "https", 3389: "rdp"}

# TODO: print the service for port 443
# TODO: print the service for port 8080, or "unknown"
# TODO: add 5985 -> "winrm"; print how many ports are known

# Part B
departments = ["Finance", "HR", "IT", "Sales"]
owners = ["anna.smith@example.com", "ben.jansen@example.com",
          "it-team@example.com", "maya.rossi@example.com"]

# TODO: build dept_owner with dict(zip(...))
# TODO: add Legal -> "legal-ops@example.com"
# TODO: with ONE update() call: HR -> "hr-team@example.com", Sales -> "sales-ops@example.com"
# TODO: print the departments in alphabetical order
