# Exercise 05.4: password policy check (solution)

MAX_ATTEMPTS = 3   # stretch
attempts = 0
accepted = False

while attempts < MAX_ATTEMPTS:
    attempts += 1
    pw = input("New password: ")

    has_upper = has_lower = has_digit = False
    for c in pw:
        if c.isupper():
            has_upper = True
        elif c.islower():
            has_lower = True
        elif c.isdigit():
            has_digit = True

    problems = []
    if len(pw) < 12:
        problems.append("must be at least 12 characters")
    if not has_upper:
        problems.append("needs an upper case letter")
    if not has_lower:
        problems.append("needs a lower case letter")
    if not has_digit:
        problems.append("needs a digit")
    if "password" in pw.lower():
        problems.append("must not contain the word 'password'")

    if not problems:
        accepted = True
        print("Password accepted.")
        break

    print("Password rejected:")
    for p in problems:
        print(f"  - {p}")

if not accepted:
    print("Too many attempts. Try again later.")
