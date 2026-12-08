# Worked example 00: a first script.
# Ask for values, calculate, print a result.
#
# Try:
#   - type "abc" for the disk size: read the error from the bottom up
#   - add a line that prints the percentage free

server = input("Server name: ")
total_gb = float(input("Disk size in GB: "))
used_gb = float(input("Used space in GB: "))

free_gb = total_gb - used_gb
print("Server:", server)
print("Free space:", free_gb, "GB")
