# Exercise 08.5: raise clear exceptions

ENVIRONMENTS = {"prod", "test", "dev"}


def validate_server(record):
    """Return (hostname, ram_gb as int, environment), or raise with a clear message."""
    # TODO:
    #   missing hostname/ram_gb/environment -> raise KeyError(...)
    #   ram_gb not a whole number           -> raise ValueError(...)
    #   ram_gb <= 0                         -> raise ValueError(...)
    #   environment not in ENVIRONMENTS     -> raise ValueError(...)
    pass


records = [
    {"hostname": "PROD-WEB01", "ram_gb": "64", "environment": "prod"},
    {"hostname": "TEST-APP03", "ram_gb": "lots", "environment": "test"},
    {"hostname": "DEV-APP04", "environment": "dev"},
    {"hostname": "PROD-DB05", "ram_gb": "0", "environment": "prod"},
    {"hostname": "UAT-WEB06", "ram_gb": "16", "environment": "uat"},
    {"hostname": "DEV-WEB07", "ram_gb": "8", "environment": "dev"},
]

# TODO: loop over records, call validate_server inside try/except,
#       print "OK  ..." for good ones and "BAD hostname: message" for bad ones
