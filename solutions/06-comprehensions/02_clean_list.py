# Exercise 06.2: clean a pasted list (solution)

raw = "  web01, DB02,,app03 , ,FS04  ,web01"

cleaned = [part.strip().upper() for part in raw.split(",") if part.strip()]
unique = sorted({part.strip().upper() for part in raw.split(",") if part.strip()})
fqdns = [f"{name}.corp.example.com" for name in unique]

print(cleaned)
print(unique)
print(fqdns)
