# Exercise 05.6: patch schedule (solution)

racks = {
    "A": ["WEB01", "WEB02"],
    "B": ["DB01", "DB02"],
    "C": ["FS01"],
    "D": ["APP01", "APP02", "APP03"],
}
nights = ["Monday", "Tuesday"]

schedule = {night: [] for night in nights}
for i, rack in enumerate(racks):
    night = nights[i % len(nights)]
    schedule[night].append(rack)

for night in nights:
    print(night)
    for rack in schedule[night]:
        for server in racks[rack]:
            print(f"  rack {rack}: {server}")
