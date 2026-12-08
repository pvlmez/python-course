# Exercise 08.3: safe input


def ask_int(prompt, minimum=None, maximum=None):
    """Ask until the user types a whole number (within the range if given)."""
    # TODO: while True: ... try: int(...) except ValueError: ...
    pass


def ask_yes_no(prompt):
    """Return True for y/yes, False for n/no (any case). Ask again otherwise."""
    # TODO
    pass


if __name__ == "__main__":
    days = ask_int("Days of logs to keep (1-365): ", 1, 365)
    if ask_yes_no(f"Delete logs older than {days} days? (y/n) "):
        print(f"OK, would delete logs older than {days} days.")
    else:
        print("Nothing deleted.")
