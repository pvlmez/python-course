# Exercise 08.3: safe input (solution)


def ask_int(prompt, minimum=None, maximum=None):
    """Ask until the user types a whole number (within the range if given)."""
    while True:
        text = input(prompt).strip()
        try:
            value = int(text)
        except ValueError:
            print(f"  '{text}' is not a whole number. Try again.")
            continue
        if minimum is not None and value < minimum:
            print(f"  Must be at least {minimum}.")
        elif maximum is not None and value > maximum:
            print(f"  Must be at most {maximum}.")
        else:
            return value


def ask_yes_no(prompt):
    """Return True for y/yes, False for n/no (any case). Ask again otherwise."""
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("y", "yes"):
            return True
        if answer in ("n", "no"):
            return False
        print("  Please answer y or n.")


if __name__ == "__main__":
    days = ask_int("Days of logs to keep (1-365): ", 1, 365)
    if ask_yes_no(f"Delete logs older than {days} days? (y/n) "):
        print(f"OK, would delete logs older than {days} days.")
    else:
        print("Nothing deleted.")
