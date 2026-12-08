# Exercise 07.3: refactor repeated code into a function

# --- server 1 ---
host = "PROD-WEB01"
total_gb = 500
used_gb = 412.3
free_pct = (total_gb - used_gb) / total_gb * 100
status = "LOW" if free_pct < 20 else "OK"
print(f"{host:<12} {total_gb - used_gb:>8.1f} GB free ({free_pct:4.1f}%) {status}")

# --- server 2 ---
host = "PROD-DB02"
total_gb = 2048
used_gb = 843.75
free_pct = (total_gb - used_gb) / total_gb * 100
status = "LOW" if free_pct < 20 else "OK"
print(f"{host:<12} {total_gb - used_gb:>8.1f} GB free ({free_pct:4.1f}%) {status}")

# --- server 3 ---
host = "TEST-APP03"
total_gb = 50
used_gb = 47.9
free_pct = (total_gb - used_gb) / total_gb * 100
status = "LOW" if free_pct < 20 else "OK"
print(f"{host:<12} {total_gb - used_gb:>8.1f} GB free ({free_pct:4.1f}%) {status}")

# TODO: replace the three blocks above with ONE function and three calls
