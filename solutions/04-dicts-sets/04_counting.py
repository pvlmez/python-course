# Exercise 04.4: counting with Counter (solution)

from collections import Counter

operating_systems = ["Windows Server 2022", "Ubuntu 22.04", "Windows Server 2019",
                     "Windows Server 2022", "RHEL 9", "Ubuntu 22.04", "Windows Server 2022"]
statuses = ["Open", "Closed", "Closed", "In Progress", "Open", "Closed", "Resolved", "Closed"]

os_counts = Counter(operating_systems)
print(os_counts)
print(os_counts.most_common(2))

status_counts = Counter(statuses)
print("Closed:", status_counts["Closed"])
total = sum(status_counts.values())          # or len(statuses)
print("Total:", total)
print("Not closed:", total - status_counts["Closed"])
