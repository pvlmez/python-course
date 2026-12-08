# Exercise 02.3: IP address parts (solution)

ip = "10.30.2.227"

parts = ip.split(".")
print(parts)
print(int(parts[0]) + 1)
print(parts[0].isdigit() and parts[1].isdigit() and parts[2].isdigit() and parts[3].isdigit())
print(".".join(parts[:3]) + ".0")
print("-".join(parts))

# Stretch
print(".".join([parts[0].zfill(3), parts[1].zfill(3), parts[2].zfill(3), parts[3].zfill(3)]))
print(f"{int(parts[0]):03}.{int(parts[1]):03}.{int(parts[2]):03}.{int(parts[3]):03}")
