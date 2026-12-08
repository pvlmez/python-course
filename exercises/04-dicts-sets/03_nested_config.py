# Exercise 04.3: nested configuration

config = {
    "smtp": {"host": "mail.example.com", "port": 587, "tls": True},
    "thresholds": {"warn_pct": 25, "crit_pct": 10},
    "admins": ["anna@example.com", "it-team@example.com"],
}

# TODO: print the SMTP host and port as "mail.example.com:587"
# TODO: change the port to 465
# TODO: add "ben@example.com" to the admins
# TODO: print how many admins there are
# TODO: add a new section "backup" with "target": r"\\nas01\backups" and "keep_days": 14
# TODO: print the proxy host, or "none", WITHOUT a KeyError (there is no proxy section)
