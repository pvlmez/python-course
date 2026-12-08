# Shared helper for module 07 (solution): parse our log format into dicts.

from pathlib import Path

LOG_DIR = Path("data/logs")


def parse_line(line):
    """Split one log line into a dict. Returns None for blank or malformed lines."""
    parts = line.split(maxsplit=4)
    if len(parts) < 5:
        return None
    date, time, level, component, message = parts
    return {
        "date": date,
        "time": time,
        "level": level,
        "component": component.strip("[]"),
        "message": message.rstrip(),
    }


def read_events(log_dir=LOG_DIR):
    """Read every *.log file in log_dir and return a list of event dicts."""
    events = []
    for path in sorted(Path(log_dir).glob("*.log")):
        with open(path, encoding="utf-8") as f:
            for line in f:
                event = parse_line(line)
                if event:
                    events.append(event)
    return events
