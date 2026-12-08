# Exercise 03.4: tuples (solution)

endpoints = [("10.0.0.1", 443), ("10.0.0.2", 22), ("10.0.0.3", 3389)]

host, port = endpoints[0]
print(f"{host}:{port}")

print(endpoints[-1][1])

a, b = "primary", "secondary"
a, b = b, a
print(a, b)

hosts = sorted(["WEB03", "DB01", "APP02", "FS04", "LB05"])
first, *middle, last = hosts
print(first, middle, last)

print(type(("WEB01")))     # <class 'str'>: parentheses alone don't make a tuple
print(type(("WEB01",)))    # <class 'tuple'>: the comma does

try:
    endpoints[0][1] = 8443
except TypeError as e:
    print("TypeError:", e)   # tuples are immutable
