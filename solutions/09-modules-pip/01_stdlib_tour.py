# Exercise 09.1: a tour of the standard library (solution)

import getpass
import math
import platform
import random
import statistics
import sys

# Part 1: about this machine
print(f"Computer: {platform.node()}")
print(f"OS:       {platform.system()} {platform.release()}")
print(f"User:     {getpass.getuser()}")
print(f"Python:   {sys.version.split()[0]}")

# Part 2: numbers
response_ms = [120, 95, 300, 110, 105, 2400, 98, 130]

print(f"Mean:   {statistics.mean(response_ms):.1f} ms")
print(f"Median: {statistics.median(response_ms):.1f} ms")
print(f"Max:    {max(response_ms)} ms")
# The one 2400 ms outlier pulls the mean up; the median ignores it.
# For "typical" response time, the median is the better number.

print("Sample:", random.sample(response_ms, 3))
print("4 KB blocks for 10,000 bytes:", math.ceil(10_000 / 4096))
