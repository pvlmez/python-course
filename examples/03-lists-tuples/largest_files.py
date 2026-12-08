# Worked example 03: the largest files from a list of sizes.
#
# Try:
#   - print the smallest three as well
#   - keep names with sizes as a list of (name, size) tuples, and sort those

sizes = [52_400, 1_250_000, 820, 98_000, 4_700_000, 15_300]

biggest = sorted(sizes, reverse=True)[:3]
print("Top 3 sizes:", biggest)

total = sum(sizes)
share = sum(biggest) / total
print(f"They are {share:.0%} of {total:,} bytes")

sizes.sort()
middle = sizes[len(sizes) // 2]
print("Median-ish size:", middle)
