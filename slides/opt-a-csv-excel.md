---
marp: true
theme: default
paginate: true
header: "Python for IT Automation"
footer: "Optional A: CSV and Excel"
style: |
  section { font-size: 26px; }
  section.lead h1 { font-size: 56px; }
  code { background: #f3f3f3; }
  table { font-size: 22px; }
  img { display: block; margin: 0 auto; }
  section.compact { font-size: 22px; }
  section.compact pre { font-size: 17px; }
  blockquote { font-size: 22px; }
---

<!-- _class: lead -->
<!-- _paginate: false -->

# Optional module A
## CSV and Excel

The two formats every IT team exchanges

---

# The csv module

Don't split on commas yourself. Fields can contain commas and quotes.

```python
import csv

with open("data/users.csv", newline="", encoding="utf-8") as f:
    reader = csv.DictReader(f)
    users = list(reader)          # a list of dicts = a table

print(len(users))                 # 60
print(users[0])
# {'username': 'ujansen', 'full_name': 'Uma Jansen', 'department': 'HR', ...}
```

`newline=""` is required by the csv module on Windows. Just always add it.

---

# From CSV text to a list of dicts

![w:1000](img/csv-dictreader.svg)

---

# Everything in a CSV is text

```python
users[0]["enabled"]       # 'True'   <- a string, not a bool!
servers[0]["ram_gb"]      # '64'     <- a string, not an int
```

Convert when you need to compare or calculate:

```python
enabled = row["enabled"] == "True"
ram = int(row["ram_gb"])
last = datetime.strptime(row["last_login"], "%Y-%m-%d %H:%M")
```

Convert as you read each row, so the rest of the code gets real numbers, booleans and dates.

---

# Filter, then write

```python
import csv

disabled = [u for u in users if u["enabled"] == "False"]

with open("output/disabled_users.csv", "w", newline="", encoding="utf-8") as f:
    writer = csv.DictWriter(f, fieldnames=["username", "full_name", "department"],
                            extrasaction="ignore")
    writer.writeheader()
    writer.writerows(disabled)
```

`extrasaction="ignore"` drops keys you didn't list in `fieldnames`.

---

# CSV quirks from the real world

| Problem | Fix |
|---|---|
| Semicolon separated (European Excel) | `csv.DictReader(f, delimiter=";")` |
| First column name looks like `﻿username` | `encoding="utf-8-sig"` |
| Excel shows accents as `Ã©` | Write with `encoding="utf-8-sig"` |
| Extra spaces in values | `value.strip()` |
| Inconsistent case (`HR` vs `hr`) | `value.strip().lower()` |

---

# Grouping and counting

```python
from collections import Counter

depts = Counter(u["department"].strip().title() for u in users)
depts.most_common(3)
# [('Operations', 14), ('Hr', 13), ('Finance', 13)]
```

`most_common()` gives the counts, largest first.

Watch out: `"HR".title()` is `"Hr"`. Clean data deliberately, check the result.

---

# Excel with openpyxl

```powershell
python -m pip install openpyxl     # already in requirements.txt
```

```python
from openpyxl import load_workbook

wb = load_workbook("data/inventory.xlsx")
print(wb.sheetnames)               # ['Laptops', 'Monitors']
ws = wb["Laptops"]

ws["A2"].value                     # 'LT-0001'   (like Range("A2").Value)
ws.cell(row=2, column=2).value     # 'HP EliteBook 840' (like Cells(2, 2))
ws.max_row, ws.max_column          # (46, 7)
```

---

# Reading rows as a table

```python
rows = ws.iter_rows(values_only=True)
header = next(rows)                   # first row
laptops = [dict(zip(header, r)) for r in rows]

laptops[0]
# {'Asset Tag': 'LT-0001', 'Model': 'HP EliteBook 840', ...,
#  'Purchase Date': datetime(2022, 4, 18, 0, 0), 'Price EUR': 1188, ...}
```

Unlike CSV, Excel gives you real numbers and dates.

---

# Writing Excel

```python
from openpyxl import Workbook
from openpyxl.styles import Font

wb = Workbook()
ws = wb.active
ws.title = "Summary"
ws.append(["Department", "Laptops", "Total EUR"])
ws.append(["Finance", 9, 10450])
ws["A1"].font = Font(bold=True)
ws.column_dimensions["A"].width = 20
wb.save("output/summary.xlsx")
```

`PermissionError` when saving? The file is **open in Excel**. Close it.

---

<!-- _class: compact -->

# openpyxl quick reference

<style scoped>table { font-size: 18px; } td code { font-size: 16px; } th, td { padding-top: 4px; padding-bottom: 4px; }</style>

| Task | Code |
|---|---|
| Open a workbook | `wb = load_workbook(path)` |
| Sheet names | `wb.sheetnames` |
| Pick a sheet | `ws = wb["Laptops"]` or `wb.active` |
| One cell | `ws["A2"].value` or `ws.cell(row=2, column=1).value` |
| All rows as values | `ws.iter_rows(min_row=2, values_only=True)` |
| Size | `ws.max_row`, `ws.max_column` |
| Add a row | `ws.append([...])` |
| Bold | `cell.font = Font(bold=True)` |
| Number format | `cell.number_format = "#,##0.00"` |
| Save | `wb.save(path)` |

openpyxl does **not** need Excel installed, and does **not** calculate formulas.
`load_workbook(path, data_only=True)` reads the last saved formula *results*.

---

# What about pandas?

`pandas` is the go-to library for heavy data work: `read_csv`, `read_excel`, `groupby`, `merge`...

We use `csv` and `openpyxl` here because:
- you see exactly what is happening
- they work for 90% of admin scripts
- pandas is easy to pick up once you know these basics

A good next step once you are comfortable with this module.

---

# Exercise A

Folder: `exercises/opt-a-csv-excel/`

| File | Task |
|---|---|
| `01_stale_accounts.py` | Find enabled users with no login in 90 days, write a CSV |
| `02_department_counts.py` | Clean the department column and count users |
| `03_inventory_summary.py` | Summarise laptops per department into a new Excel file |

**Suggested time: 50 minutes**
