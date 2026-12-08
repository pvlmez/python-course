# Worked example 02: an aligned report with f-strings.
#
# Try:
#   - make the host column 14 wide
#   - add a column showing total size with a thousands separator

print(f"{'Host':<12}{'Free GB':>10}{'Free %':>9}")
print("-" * 31)

host, free_gb, total_gb = "PROD-WEB01", 87.7, 500
print(f"{host:<12}{free_gb:>10.1f}{free_gb / total_gb:>9.1%}")

host, free_gb, total_gb = "PROD-DB02", 1204.25, 2048
print(f"{host:<12}{free_gb:>10,.1f}{free_gb / total_gb:>9.1%}")
