# Worked example 01: estimate how long a file copy takes over the network.
#
# Try:
#   - what if the link is only 80% efficient? Add an EFFICIENCY constant.
#   - show the result in hours and minutes using // and %

size_gb = 50
speed_mbit = 100                      # network speed in megabits per second

size_bits = size_gb * 1024 ** 3 * 8   # GB -> bytes -> bits
speed_bits = speed_mbit * 1_000_000   # network speeds use 1000, not 1024

seconds = size_bits / speed_bits
minutes = seconds / 60

print("Transfer takes about", round(minutes, 1), "minutes")
