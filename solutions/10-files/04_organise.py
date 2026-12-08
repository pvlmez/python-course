# Exercise 10.4: organise a folder safely (solution)
# Run once with DRY_RUN = True, check the output, then set DRY_RUN = False.

import shutil
from collections import Counter
from pathlib import Path

SOURCE = Path("data/messy_downloads")
FOLDER = Path("output/downloads_copy")
DRY_RUN = True
TYPES = {".pdf": "Documents", ".docx": "Documents", ".txt": "Documents", ".pptx": "Documents",
         ".xlsx": "Spreadsheets", ".csv": "Spreadsheets",
         ".png": "Images", ".jpg": "Images",
         ".zip": "Archives", ".exe": "Installers", ".msi": "Installers"}

# Work on a fresh copy so the sample data is never touched.
shutil.rmtree(FOLDER, ignore_errors=True)
shutil.copytree(SOURCE, FOLDER)
# Pretend an earlier run already sorted one file, so a name clash happens.
(FOLDER / "Documents").mkdir()
(FOLDER / "Documents" / "minutes.pdf").write_text("from an earlier run\n")


def free_name(target):
    """Return target, or target with " (2)", " (3)"... added if it already exists."""
    candidate = target
    n = 2
    while candidate.exists():
        candidate = target.with_name(f"{target.stem} ({n}){target.suffix}")
        n += 1
    return candidate


summary = Counter()
for p in sorted(FOLDER.iterdir()):
    if not p.is_file():
        continue
    subfolder = TYPES.get(p.suffix.lower(), "Other")
    target = free_name(FOLDER / subfolder / p.name)
    if DRY_RUN:
        print(f"would move {p.name} -> {subfolder}/{target.name}")
    else:
        target.parent.mkdir(exist_ok=True)
        shutil.move(p, target)
        print(f"moved {p.name} -> {subfolder}/{target.name}")
    summary[subfolder] += 1

print()
print("Dry run, nothing moved." if DRY_RUN else "Done.")
for subfolder, count in summary.most_common():
    print(f"  {subfolder:<13} {count}")
