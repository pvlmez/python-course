# Exercise 04.2: lookup tables (solution)

PORT_NAMES = {22: "ssh", 53: "dns", 80: "http", 443: "https", 3389: "rdp"}

print(PORT_NAMES[443])
print(PORT_NAMES.get(8080, "unknown"))
PORT_NAMES[5985] = "winrm"
print(len(PORT_NAMES), "ports known")

departments = ["Finance", "HR", "IT", "Sales"]
owners = ["anna.smith@example.com", "ben.jansen@example.com",
          "it-team@example.com", "maya.rossi@example.com"]

dept_owner = dict(zip(departments, owners))
dept_owner["Legal"] = "legal-ops@example.com"
dept_owner.update({"HR": "hr-team@example.com", "Sales": "sales-ops@example.com"})
print(sorted(dept_owner))
print(dept_owner)
