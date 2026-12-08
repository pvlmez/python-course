# Exercise 01.2: uptime (solution)

uptime_seconds = int(input("Uptime in seconds: "))

days = uptime_seconds // 86_400
remaining = uptime_seconds % 86_400
hours = remaining // 3_600
remaining = remaining % 3_600
minutes = remaining // 60
seconds = remaining % 60

print(days, "days,", hours, "hours,", minutes, "minutes,", seconds, "seconds")

# Stretch: the same with divmod
days, rest = divmod(uptime_seconds, 86_400)
hours, rest = divmod(rest, 3_600)
minutes, seconds = divmod(rest, 60)
print(days, "days,", hours, "hours,", minutes, "minutes,", seconds, "seconds")
