# Exercise 02.1: hostname cleanup (solution)

raw = "  Prod-Web01.Corp.Example.COM  \n"

fqdn = raw.strip().lower()
short_name, _, domain = fqdn.partition(".")
short_name = short_name.upper()
environment = short_name.split("-")[0]

print(f"FQDN:        {fqdn}")
print(f"Short name:  {short_name}")
print(f"Domain:      {domain}")
print(f"Environment: {environment}")

# Stretch
role_and_number = short_name.split("-")[1]          # 'WEB01'
role = role_and_number.rstrip("0123456789")         # 'WEB'
number = int(role_and_number[len(role):])           # 1
print(f"Role: {role}, number: {number}")
