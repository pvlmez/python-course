# Exercise 03.2: statistics on a list of numbers (solution)

disk_free = [11, 4, 85, 71, 23, 9, 67, 45]

print("Min:", min(disk_free))
print("Max:", max(disk_free))
print("Average:", round(sum(disk_free) / len(disk_free), 1))
ordered = sorted(disk_free)
print("Sorted:", ordered)
print("Three lowest:", ordered[:3])

# Stretch: median of an even-length list
mid = len(ordered) // 2
median = (ordered[mid - 1] + ordered[mid]) / 2 if len(ordered) % 2 == 0 else ordered[mid]
print("Median:", median)
