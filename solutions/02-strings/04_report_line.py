# Exercise 02.4: an aligned report (solution)

host1, total1, free1 = "PROD-WEB01", 500, 87.7
host2, total2, free2 = "PROD-DB02", 2048, 1204.25
host3, total3, free3 = "TEST-APP03", 50, 2.1

print(f"{'Disk report':^42}")       # stretch
print(f"{'Host':<12}{'Total GB':>12}{'Free GB':>10}{'Free %':>8}")
print("-" * 42)
print(f"{host1:<12}{total1:>12,.1f}{free1:>10,.1f}{free1 / total1:>8.1%}")
print(f"{host2:<12}{total2:>12,.1f}{free2:>10,.1f}{free2 / total2:>8.1%}")
print(f"{host3:<12}{total3:>12,.1f}{free3:>10,.1f}{free3 / total3:>8.1%}")
