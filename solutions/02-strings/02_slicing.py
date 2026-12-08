# Exercise 02.2: slicing (solution)

serial = "DL-2026-0451-NL"
stamp = "2026-11-03 08:15:42"
mac = "00:1A:2B:3C:4D:5E"

print("Year:", serial[3:7])
print("Number:", serial[8:12])
print("Country:", serial[-2:])

print("Date:", stamp[:10])
print("Time:", stamp[11:])
print("Hour:", stamp[11:13])

print("MAC end:", mac[-5:].replace(":", ""), "(or with the colon:", mac[-5:] + ")")

# Stretch
print(serial[::-1])
print(mac[::2])
