# Worked example 01: split seconds of uptime into days, hours, minutes, seconds.
#
# Try:
#   - use divmod() to do each step in one line: days, remaining = divmod(uptime_seconds, 86_400)
#   - ask the user for the number of seconds with input()

uptime_seconds = 1_234_567

days = uptime_seconds // 86_400            # 86,400 seconds in a day
remaining = uptime_seconds % 86_400

hours = remaining // 3_600
remaining = remaining % 3_600

minutes = remaining // 60
seconds = remaining % 60

print("Up for", days, "days", hours, "hours", minutes, "minutes", seconds, "seconds")
