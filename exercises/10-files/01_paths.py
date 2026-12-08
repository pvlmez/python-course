# Exercise 10.1: paths
from pathlib import Path

p = Path("data/logs/app-2026-11-02.log")

# TODO 1: print p.name, p.stem, p.suffix, p.parent and p.parent.name
# TODO 2: does it exist? is it a file? (p.exists(), p.is_file())
# TODO 3: build Path("output") / "reports" / "app-2026-11-02.csv" from p
#         (hint: p.with_suffix(".csv").name)
# TODO 4: print the full absolute path: p.resolve()
# TODO 5: the folder this script lives in: Path(__file__).resolve().parent
# TODO 6: make the path for a backup file next to p: "app-2026-11-02.log.bak"
#         (hint: p.with_name(p.name + ".bak"))
