# Exercise 10.1: paths (solution)
from pathlib import Path

p = Path("data/logs/app-2026-11-02.log")

print("name:  ", p.name)            # app-2026-11-02.log
print("stem:  ", p.stem)            # app-2026-11-02
print("suffix:", p.suffix)          # .log
print("parent:", p.parent)          # data/logs
print("parent name:", p.parent.name)

print("exists:", p.exists(), "is file:", p.is_file())

report = Path("output") / "reports" / p.with_suffix(".csv").name
print("report:", report)

print("absolute:", p.resolve())
print("script folder:", Path(__file__).resolve().parent)

backup = p.with_name(p.name + ".bak")
print("backup:", backup)
