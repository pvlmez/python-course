# Worked example 02: pull the parts out of a messy hostname.
#
# Try:
#   - change raw to "  test-db12.eu.example.net" and check every line still works
#   - what happens with a value that has no dot at all?

raw = "  Prod-Web01.Corp.Example.COM \n"

fqdn = raw.strip().lower()                   # 'prod-web01.corp.example.com'
short, _, domain = fqdn.partition(".")       # split at the first dot
short = short.upper()                        # 'PROD-WEB01'
env, _, role_num = short.partition("-")      # 'PROD', 'WEB01'
role = role_num.rstrip("0123456789")         # 'WEB'
number = int(role_num[len(role):])           # 1

print("FQDN:", fqdn)
print("Short:", short, "| Domain:", domain)
print("Env:", env, "| Role:", role, "| Number:", number)
