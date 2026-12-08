# Exercise 09.3 (solution): the functions now live in netutils.py

from netutils import same_subnet

gateway = "10.10.4.1"
hosts = ["10.10.4.158", "10.10.6.12", "10.10.4.7", "10.30.2.227"]
for host in hosts:
    where = "local" if same_subnet(host, gateway) else "routed"
    print(f"{host:<15} {where}")
