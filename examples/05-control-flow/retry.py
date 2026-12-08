# Worked example 05: retry something a limited number of times.
#
# Try:
#   - change the success chance to 0.05 and watch it give up
#   - print how long the script waited in total

import random
import time

MAX_ATTEMPTS = 5
attempt = 0
connected = False

while attempt < MAX_ATTEMPTS and not connected:
    attempt += 1
    print(f"Attempt {attempt}...")
    connected = random.random() < 0.3     # pretend: 30% chance it works
    if not connected:
        time.sleep(0.5 * attempt)          # wait a bit longer each time

print("Connected!" if connected else f"Gave up after {attempt} attempts")
