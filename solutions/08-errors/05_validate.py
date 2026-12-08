# Exercise 08.5: raise clear exceptions (solution)

ENVIRONMENTS = {"prod", "test", "dev"}


def validate_server(record):
    """Return (hostname, ram_gb as int, environment), or raise with a clear message."""
    for key in ("hostname", "ram_gb", "environment"):
        if key not in record:
            raise KeyError(f"missing field '{key}'")
    try:
        ram = int(record["ram_gb"])
    except ValueError:
        raise ValueError(f"ram_gb must be a whole number, got {record['ram_gb']!r}") from None
    if ram <= 0:
        raise ValueError(f"ram_gb must be positive, got {ram}")
    env = record["environment"]
    if env not in ENVIRONMENTS:
        raise ValueError(f"environment must be one of {sorted(ENVIRONMENTS)}, got {env!r}")
    return record["hostname"], ram, env


records = [
    {"hostname": "PROD-WEB01", "ram_gb": "64", "environment": "prod"},
    {"hostname": "TEST-APP03", "ram_gb": "lots", "environment": "test"},
    {"hostname": "DEV-APP04", "environment": "dev"},
    {"hostname": "PROD-DB05", "ram_gb": "0", "environment": "prod"},
    {"hostname": "UAT-WEB06", "ram_gb": "16", "environment": "uat"},
    {"hostname": "DEV-WEB07", "ram_gb": "8", "environment": "dev"},
]

for rec in records:
    try:
        host, ram, env = validate_server(rec)
    except (KeyError, ValueError) as e:
        # str(KeyError) adds quotes, so use e.args[0] for a clean message
        print(f"BAD {rec.get('hostname', '?')}: {e.args[0]}")
    else:
        print(f"OK  {host} ({env}, {ram} GB)")
