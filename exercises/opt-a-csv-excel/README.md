# Optional exercise A: CSV and Excel

**Suggested time: 50 minutes**

## 01_stale_accounts.py
Read `data/users.csv`. Find **enabled** accounts (`enabled` is the text `"True"`) whose last
login is more than 90 days before `TODAY`, or that have never logged in (empty `last_login`).

Write them to `output/stale_accounts.csv` with the columns
`username, full_name, department, last_login, days_inactive`. Write `never` when there is
no last login. Print how many you found. (Expected: 20.)

Open the result in Excel to check it.

**Stretch**
- Sort the report so the most inactive accounts come first, with "never" at the top.
- Write the file with `encoding="utf-8-sig"` so Excel shows accented names correctly.

## 02_department_counts.py
The `department` column is dirty. First print the distinct raw values and spot the problem.
Then clean each value (spaces, inconsistent case) and count users per department, most first.

**Stretch:** for each department, count enabled and disabled users.

## 03_inventory_summary.py
Read the **Laptops** sheet of `data/inventory.xlsx` with `openpyxl`. Per department,
calculate the number of laptops, the total price and the average price. Write a new
workbook `output/inventory_summary.xlsx` with a bold header row, a TOTAL row and
sensible column widths.

**Stretch:** add a second sheet, "Out of warranty", listing each laptop whose
`Purchase Date` plus `Warranty Years` is before `TODAY`.
(Hint: `bought.replace(year=bought.year + years)`.)
