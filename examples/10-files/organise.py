# Worked example 10: sort a messy folder into subfolders, safely.
# Run from the repository root:  python examples/10-files/organise.py
# Reset the folder afterwards:   python data/make_sample_data.py
#
# Try:
#   - run it with DRY_RUN = True, read the output, then set it to False
#   - run it twice: what does the second run do?

import shutil
from pathlib import Path

FOLDER = Path("data/messy_downloads")
DRY_RUN = True
TYPES = {".pdf": "Documents", ".docx": "Documents", ".xlsx": "Spreadsheets",
         ".csv": "Spreadsheets", ".png": "Images", ".jpg": "Images", ".zip": "Archives"}

for p in sorted(FOLDER.iterdir()):
    if not p.is_file():
        continue
    target = FOLDER / TYPES.get(p.suffix.lower(), "Other") / p.name
    if target.exists():
        print(f"SKIP {p.name}: already exists in {target.parent.name}")
    elif DRY_RUN:
        print(f"would move {p.name} -> {target.parent.name}/")
    else:
        target.parent.mkdir(exist_ok=True)
        shutil.move(p, target)
        print(f"moved {p.name} -> {target.parent.name}/")
