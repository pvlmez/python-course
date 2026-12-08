# Exercise 10.5: read a key=value settings file (solution)
from pathlib import Path

SETTINGS = Path("exercises/10-files/settings.txt")


def convert(value):
    """'25' -> 25, 'true'/'false' (any case) -> True/False, anything else unchanged."""
    if value.isdigit():
        return int(value)
    if value.lower() in ("true", "false"):
        return value.lower() == "true"
    return value


def read_settings(path):
    """Return a dict of settings. Report lines without '=' and skip them."""
    settings = {}
    with open(path, encoding="utf-8") as f:
        for number, line in enumerate(f, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                print(f"warning: {path.name} line {number} has no '=': {line!r}")
                continue
            key, value = line.split("=", 1)
            settings[key.strip()] = convert(value.strip())
    return settings


settings = read_settings(SETTINGS)
for key, value in settings.items():
    print(f"{key:<14} = {value!r}")

if settings["send_email"]:
    print(f"\nWould email the report to {settings['email_to']}")
