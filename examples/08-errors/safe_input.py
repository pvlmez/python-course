# Worked example 08: keep asking until the input is valid.
#
# Try:
#   - type 3.5, "", "  42  " and -1: which messages do you get?
#   - write ask_float() the same way


def ask_int(prompt, minimum=None, maximum=None):
    """Keep asking until the user types a whole number in range."""
    while True:
        text = input(prompt)
        try:
            value = int(text)
        except ValueError:
            print(f"  '{text}' is not a whole number.")
            continue
        if minimum is not None and value < minimum:
            print(f"  Must be at least {minimum}.")
        elif maximum is not None and value > maximum:
            print(f"  Must be at most {maximum}.")
        else:
            return value


if __name__ == "__main__":
    days = ask_int("Days of logs to keep (1-365): ", 1, 365)
    print(f"Keeping {days} days of logs.")
