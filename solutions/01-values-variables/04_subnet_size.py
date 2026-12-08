# Exercise 01.4: subnet size (solution)

prefix = int(input("Prefix length: "))

addresses = 2 ** (32 - prefix)
usable = addresses - 2

print("Addresses:", addresses)
print("Usable hosts:", usable)

# Stretch
print("/24 networks in a /16:", 2 ** (24 - 16))
print("/27 networks in a /24:", 2 ** (27 - 24))
