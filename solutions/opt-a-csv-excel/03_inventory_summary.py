# Exercise A.3: laptop inventory summary in Excel (solution)
# Run from the repository root:  python solutions/opt-a-csv-excel/03_inventory_summary.py

from datetime import datetime
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font

TODAY = datetime(2026, 12, 7)
OUTPUT = Path("output/inventory_summary.xlsx")

wb_in = load_workbook("data/inventory.xlsx")
ws_in = wb_in["Laptops"]

rows = ws_in.iter_rows(values_only=True)
header = next(rows)
laptops = [dict(zip(header, r)) for r in rows]
print(f"Read {len(laptops)} laptops")

# Group by department
summary = {}
for lt in laptops:
    dept = lt["Department"]
    s = summary.setdefault(dept, {"count": 0, "total": 0})
    s["count"] += 1
    s["total"] += lt["Price EUR"]

wb_out = Workbook()
ws = wb_out.active
ws.title = "By department"
ws.append(["Department", "Laptops", "Total EUR", "Average EUR"])
for dept in sorted(summary):
    s = summary[dept]
    ws.append([dept, s["count"], s["total"], round(s["total"] / s["count"], 2)])
ws.append(["TOTAL", sum(s["count"] for s in summary.values()),
           sum(s["total"] for s in summary.values()), None])

for cell in ws[1]:
    cell.font = Font(bold=True)
for cell in ws[ws.max_row]:
    cell.font = Font(bold=True)
for col in ["C", "D"]:
    for cell in ws[col][1:]:
        cell.number_format = "#,##0.00"
ws.column_dimensions["A"].width = 16
ws.column_dimensions["C"].width = 14
ws.column_dimensions["D"].width = 14

# Stretch: laptops out of warranty on a second sheet
ws2 = wb_out.create_sheet("Out of warranty")
ws2.append(["Asset Tag", "Model", "Assigned To", "Purchase Date", "Warranty Ended"])
expired = 0
for lt in laptops:
    bought = lt["Purchase Date"]
    ends = bought.replace(year=bought.year + lt["Warranty Years"])
    if ends < TODAY:
        ws2.append([lt["Asset Tag"], lt["Model"], lt["Assigned To"], bought.date(), ends.date()])
        expired += 1
for cell in ws2[1]:
    cell.font = Font(bold=True)
for col in ["A", "B", "C", "D", "E"]:
    ws2.column_dimensions[col].width = 20

OUTPUT.parent.mkdir(parents=True, exist_ok=True)
wb_out.save(OUTPUT)
print(f"{len(summary)} departments, {expired} laptop(s) out of warranty. Saved {OUTPUT}")
