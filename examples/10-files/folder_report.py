# Worked example 10: size and count of files per extension.
# Run from the repository root:  python examples/10-files/folder_report.py
#
# Try:
#   - point it at Path.home() / "Downloads"
#   - use rglob("*") to include subfolders

from pathlib import Path

folder = Path("data/messy_downloads")
size_by_ext = {}
count_by_ext = {}

for p in folder.iterdir():
    if p.is_file():
        ext = p.suffix.lower() or "(none)"
        size_by_ext[ext] = size_by_ext.get(ext, 0) + p.stat().st_size
        count_by_ext[ext] = count_by_ext.get(ext, 0) + 1

for ext in sorted(size_by_ext, key=size_by_ext.get, reverse=True):
    print(f"{ext:<8}{count_by_ext[ext]:>4} files {size_by_ext[ext] / 1024:>8.1f} KB")
