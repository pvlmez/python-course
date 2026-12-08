# Exercise 10.5: read a key=value settings file
from pathlib import Path

SETTINGS = Path("exercises/10-files/settings.txt")


def convert(value):
    """'25' -> 25, 'true'/'false' (any case) -> True/False, anything else unchanged."""
    # TODO
    pass


def read_settings(path):
    """Return a dict of settings. Report lines without '=' and skip them."""
    settings = {}
    # TODO: open the file, enumerate the lines (start=1)
    #       strip; skip blank lines and comments
    #       no "=" in line -> print a warning with the line number, continue
    #       key, value = line.split("=", 1)  (only the first "=")
    #       settings[key.strip()] = convert(value.strip())
    return settings


settings = read_settings(SETTINGS)
for key, value in settings.items():
    print(f"{key:<14} = {value!r}")
