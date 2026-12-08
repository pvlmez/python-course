# Exercise 01.3: transfer time (solution)

import math

size_gb = float(input("Size in GB: "))
speed_mbit = float(input("Speed in Mbit/s: "))

size_bits = size_gb * 1024 ** 3 * 8
speed_bits_per_second = speed_mbit * 1_000_000
minutes = size_bits / speed_bits_per_second / 60

print("About", round(minutes, 1), "minutes")

# Stretch
whole_minutes = math.ceil(minutes)
print(whole_minutes // 60, "h", whole_minutes % 60, "min")
