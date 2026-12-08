# Exercise 00: a first calculation

server = input("Server name: ")
total_gb = float(input("Disk size in GB: "))
used_gb = float(input("Used space in GB: "))

free_gb = total_gb - used_gb
print("Server:", server)
print("Free space:", free_gb, "GB")

# TODO: calculate the percentage free and print it
