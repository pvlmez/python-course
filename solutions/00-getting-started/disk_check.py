# Exercise 00: a first calculation (solution)

server = input("Server name: ")
total_gb = float(input("Disk size in GB: "))
used_gb = float(input("Used space in GB: "))

free_gb = total_gb - used_gb
free_pct = free_gb / total_gb * 100

print("Server:", server)
print("Free space:", free_gb, "GB")
print("Free:", round(free_pct, 2), "%")
