# Exercise 01.1: disk report (solution)

drive = "C:"
total_gb = 500
used_gb = 412.3

free_gb = total_gb - used_gb
free_pct = free_gb / total_gb * 100
low_space = free_pct < 20

print("Drive", drive, "free", round(free_gb, 1), "GB of", total_gb, "GB (" + str(round(free_pct, 1)), "%)")
print("Low on space:", low_space)

# Stretch
needs_attention = low_space and drive == "C:"
print("Needs attention:", needs_attention)
