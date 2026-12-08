# Exercise 07.5: flexible arguments


def make_report_line(host, *values, sep=" | ", upper=False):
    """Join a host and any number of values into one line."""
    # TODO
    pass


if __name__ == "__main__":
    assert make_report_line("web01", "OK", "11%") == "web01 | OK | 11%"
    assert make_report_line("web01", "OK", sep=", ", upper=True) == "WEB01, OK"
    assert make_report_line("db02") == "db02"
    assert make_report_line("db02", 64, "GB") == "db02 | 64 | GB"     # non-strings too
    print("make_report_line works.")
