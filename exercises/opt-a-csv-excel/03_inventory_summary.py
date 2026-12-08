# Exercise A.3: laptop inventory summary in Excel
# Run from the repository root:  python exercises/opt-a-csv-excel/03_inventory_summary.py

from datetime import datetime
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Font

TODAY = datetime(2026, 12, 7)
OUTPUT = Path("output/inventory_summary.xlsx")

wb_in = load_workbook("data/inventory.xlsx")
ws_in = wb_in["Laptops"]

# TODO: turn the sheet into a list of dicts called laptops
#       rows = ws_in.iter_rows(values_only=True); header = next(rows); ...

# TODO: group by "Department": count and total of "Price EUR"
summary = {}

# TODO: create a new Workbook, title the sheet "By department",
#       append a header row, one row per department (with average), and a TOTAL row
#       make the header and TOTAL rows bold, widen column A

# TODO: save to OUTPUT (create the folder first). Close the file in Excel if saving fails!
