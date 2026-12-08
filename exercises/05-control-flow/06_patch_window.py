# Exercise 05.6: patch schedule

racks = {
    "A": ["WEB01", "WEB02"],
    "B": ["DB01", "DB02"],
    "C": ["FS01"],
    "D": ["APP01", "APP02", "APP03"],
}
nights = ["Monday", "Tuesday"]

# TODO: build schedule = {"Monday": [...racks...], "Tuesday": [...]}
#       loop over enumerate(racks) and use i % len(nights) to pick the night

# TODO: nested loop: for each night, for each rack that night, for each server: print it
