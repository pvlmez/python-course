# Exercise 07.5: flexible arguments (solution)


def make_report_line(host, *values, sep=" | ", upper=False):
    """Join a host and any number of values into one line."""
    line = sep.join([host] + [str(v) for v in values])
    return line.upper() if upper else line


def add_tag(tag, tags=None):
    """Return tags with tag added. Safe default: a new list per call."""
    if tags is None:
        tags = []
    tags.append(tag)
    return tags


if __name__ == "__main__":
    assert make_report_line("web01", "OK", "11%") == "web01 | OK | 11%"
    assert make_report_line("web01", "OK", sep=", ", upper=True) == "WEB01, OK"
    assert make_report_line("db02") == "db02"
    assert make_report_line("db02", 64, "GB") == "db02 | 64 | GB"
    assert add_tag("a") == ["a"]
    assert add_tag("b") == ["b"]        # not ['a', 'b']
    print("make_report_line works.")
