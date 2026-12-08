# Exercise 10.4: organise a folder safely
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
    # TODO: while the candidate exists, try the next number
    #       (hint: target.with_name(f"{target.stem} ({n}){target.suffix}"))
    pass


# TODO: for each file in sorted(FOLDER.iterdir()):
#         subfolder = TYPES.get(suffix, "Other")
#         target = free_name(FOLDER / subfolder / p.name)
#         dry run: print "would move ..."; otherwise mkdir + shutil.move + print "moved ..."
#         count the files per subfolder (Counter)
# TODO: print the summary
