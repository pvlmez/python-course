# Exercise 04.3: nested configuration (solution)

config = {
    "smtp": {"host": "mail.example.com", "port": 587, "tls": True},
    "thresholds": {"warn_pct": 25, "crit_pct": 10},
    "admins": ["anna@example.com", "it-team@example.com"],
}

print(f"{config['smtp']['host']}:{config['smtp']['port']}")
config["smtp"]["port"] = 465
config["admins"].append("ben@example.com")
print(len(config["admins"]), "admins")
config["backup"] = {"target": r"\\nas01\backups", "keep_days": 14}

# get("proxy", {}) returns an empty dict when there is no proxy section,
# so the second .get() has something to work on. Without the {} it would
# return None, and None.get(...) raises AttributeError.
print("Proxy:", config.get("proxy", {}).get("host", "none"))
print(config)
