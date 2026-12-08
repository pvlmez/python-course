# Exercise 02.5: usernames and email addresses (solution)

name1 = "  anna SMITH "
name2 = "Jean-Luc  Picard"
name3 = "o'brien miles"

first, last = name1.strip().lower().split()
print(f"{first[0] + last:<10} {first}.{last}@example.com")

first, last = name2.strip().lower().split()      # split() handles the double space
print(f"{first[0] + last:<10} {first}.{last}@example.com")

first, last = name3.strip().lower().split()
username = (first[0] + last).replace("'", "")
print(f"{username:<10} {first.replace(chr(39), '')}.{last}@example.com")
# The rule gives "omiles": the name was in "last first" order.
# Code can only be as good as the data. Flag such names for a human to check.
