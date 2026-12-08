---
marp: true
theme: default
paginate: true
header: "Python for IT Automation"
footer: "10 Files and folders"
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

# Module 10
## Files and folders

Paths, reading, writing, listing, moving, safely

---

# In this module

- Paths with `pathlib`
- Relative and absolute paths; the working directory
- Reading text files: all at once, line by line
- `with` and encodings
- Writing and appending
- Listing folders: `iterdir`, `glob`, `rglob`
- File details: size and timestamps
- Creating, copying, moving, deleting
- The dry-run habit
- Worked examples: folder report, clean-up, merging logs

---

# Paths are objects

![w:1000](img/path-anatomy.svg)

---

# Building paths

```python
from pathlib import Path

data = Path("data")
users = data / "users.csv"           # join with / on every operating system
logs = Path("data", "logs")          # or pass several parts

print(users)                         # data\users.csv on Windows
users.exists()                       # True
users.is_file(), users.is_dir()      # (True, False)
users.with_suffix(".bak")            # data\users.bak
users.with_name("old_users.csv")     # data\old_users.csv
```

No more `"C:\\Users\\..."` and no string concatenation of paths.

---

# Relative vs absolute paths

```python
Path("data/users.csv")                       # relative: to the working directory
Path(r"C:\Data\users.csv")                   # absolute
Path(r"\\fileserver\share\IT\users.csv")     # UNC network path

Path.cwd()                         # the current working directory
Path.home()                        # C:\Users\you
Path.home() / "Downloads"
Path("data/users.csv").resolve()   # the full absolute path
Path(__file__).resolve().parent    # the folder this script lives in
```

Relative paths depend on **where you run the script from**. Run from the course folder, or build paths from `__file__`.

---

# Reading a whole file

```python
from pathlib import Path

text = Path("data/logs/app-2026-11-02.log").read_text(encoding="utf-8")

print(len(text), "characters")
lines = text.splitlines()
print(len(lines), "lines")
print(lines[0])
```

Fine for files up to a few hundred MB. For bigger files, read line by line.

---

# Opening files: with

![w:1000](img/with-statement.svg)

```python
with open("data/logs/app-2026-11-02.log", encoding="utf-8") as f:
    for line in f:                   # one line at a time, any file size
        if " ERROR " in line:
            print(line.rstrip())     # each line ends with "\n"
```

---

# Other ways to read

```python
with open(path, encoding="utf-8") as f:
    first = f.readline()             # one line
    rest = f.readlines()             # remaining lines, as a list
    # or: everything = f.read()

lines = Path(path).read_text(encoding="utf-8").splitlines()   # no "\n"
```

Looping over the file object (`for line in f`) is the most common and the most memory-friendly.

---

# Encodings: always say UTF-8

```python
open(path, encoding="utf-8")
Path(path).read_text(encoding="utf-8")
```

On Windows the default encoding is often **not** UTF-8, so `Müller` or `Éric` can come out garbled or fail with `UnicodeDecodeError`.

| Symptom | Try |
|---|---|
| First column name is `\ufeffusername` | `encoding="utf-8-sig"` (UTF-8 with a BOM) |
| `UnicodeDecodeError` on an old file | `encoding="cp1252"` (Windows Western) |
| Excel shows `Ã©` in your output | write with `encoding="utf-8-sig"` |

---

# File modes

![w:1000](img/file-modes.svg)

---

# Writing files

```python
from pathlib import Path

out = Path("output/report.txt")
out.parent.mkdir(parents=True, exist_ok=True)     # make the folder if needed

out.write_text("Disk report\n", encoding="utf-8")  # create or replace

with open(out, "a", encoding="utf-8") as f:       # add more
    f.write("PROD-WEB01: WARNING\n")
    print("PROD-DB02: OK", file=f)                 # print can write to a file
```

- `write()` does **not** add a newline: include `"\n"` yourself
- `print(..., file=f)` adds it for you

---

# Building output in a list

A tidy pattern: collect lines, write once.

```python
lines = ["Disk report", "=" * 11]
for host, status in results:
    lines.append(f"{host:<12} {status}")

Path("output/report.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
```

The file is only written if everything before it worked.

---

# Listing a folder

```python
from pathlib import Path

folder = Path("data/messy_downloads")

for p in folder.iterdir():               # everything directly inside
    print(p.name)

for p in folder.glob("*.pdf"):           # matching a pattern
    print(p.name)

for p in Path("data").rglob("*.log"):    # recursive: all subfolders
    print(p)

files = sorted(p for p in folder.iterdir() if p.is_file())
```

Patterns: `*` any characters, `?` one character, `[abc]` one of these.

---

# File details

```python
from datetime import datetime

p = Path("data/users.csv")
info = p.stat()

info.st_size                                  # size in bytes
datetime.fromtimestamp(info.st_mtime)         # last modified
p.suffix.lower()                              # '.csv'
```

Files older than 30 days:

```python
from datetime import datetime, timedelta

cutoff = (datetime.now() - timedelta(days=30)).timestamp()
old = [p for p in folder.iterdir() if p.is_file() and p.stat().st_mtime < cutoff]
```

---

# Worked example: folder size report

`examples/10-files/folder_report.py`

```python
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
```

---

# Creating, copying, moving, deleting

```python
import shutil
from pathlib import Path

Path("output/archive/2026").mkdir(parents=True, exist_ok=True)   # make folders

shutil.copy2("data/users.csv", "output/archive/")       # copy a file (keeps dates)
shutil.copytree("data/logs", "output/logs_copy")         # copy a folder
shutil.move("output/a.txt", "output/archive/a.txt")      # move or rename
Path("output/b.txt").rename("output/c.txt")              # rename, same folder/drive

Path("output/c.txt").unlink(missing_ok=True)             # delete a file
shutil.rmtree("output/logs_copy")                        # delete a whole folder
Path("output/empty_dir").rmdir()                         # delete an EMPTY folder
```

---

# No undo

- `unlink()` and `rmtree()` do **not** use the Recycle Bin
- `"w"` mode empties a file the moment it opens
- `move` and `rename` can overwrite an existing target

Two habits that make file scripts safe:
1. **Dry run first**
2. **Never overwrite** without checking `target.exists()`

---

# The dry-run habit

![w:1000](img/dry-run.svg)

```python
DRY_RUN = True

for p in folder.glob("*.tmp"):
    if DRY_RUN:
        print(f"Would delete {p}")
    else:
        p.unlink()
        print(f"Deleted {p}")
```

---

<!-- _class: compact -->

# Worked example: organise downloads

`examples/10-files/organise.py`

```python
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
```

Reset the sample folder any time: `python data/make_sample_data.py`

---

<!-- _class: compact -->

# Worked example: merge log files

`examples/10-files/merge_errors.py`

```python
from pathlib import Path

out_path = Path("output/all_errors.txt")
out_path.parent.mkdir(exist_ok=True)

total = 0
with open(out_path, "w", encoding="utf-8") as out:
    for log in sorted(Path("data/logs").glob("*.log")):
        with open(log, encoding="utf-8") as f:
            for line in f:
                if " ERROR " in line:
                    out.write(f"{log.name}: {line}")
                    total += 1

print(f"{total} error lines written to {out_path}")
```

Two files open at once: one `with` inside another.

---

# Windows-specific gotchas

| Problem | Cause | Fix |
|---|---|---|
| `PermissionError` | File open in Excel, Explorer preview, antivirus | Close it, retry |
| Path with `\n` or `\t` breaks | Backslash escapes | `r"..."` or `pathlib` |
| `FileNotFoundError` for a file you can see | Wrong working directory | Check `Path.cwd()`; use `resolve()` |
| Very long paths fail | 260-character limit | Shorter folders, or enable long paths |
| Files "in use" in OneDrive folders | Sync locks | Work outside synced folders |

---

# Summary

- `Path` objects: join with `/`, inspect with `.name`, `.stem`, `.suffix`, `.parent`
- Relative paths depend on the working directory
- `with open(path, encoding="utf-8") as f:` closes the file for you
- `"r"` reads, `"w"` replaces, `"a"` appends
- `iterdir`, `glob`, `rglob` list files; `stat()` gives size and dates
- `shutil` copies and moves; `unlink` and `rmtree` delete, with no undo
- Dry run first, and never overwrite without checking

---

# Exercise 10

Folder: `exercises/10-files/`

| File | Task |
|---|---|
| `01_paths.py` | Take paths apart and build new ones |
| `02_folder_report.py` | Count files and size per extension; three largest files |
| `03_find_errors.py` | Collect every ERROR line from all logs into one file |
| `04_organise.py` | Sort `messy_downloads` into subfolders, with dry run and no overwrites |
| `05_config_file.py` | Read a `key=value` settings file into a dict |
| `06_old_files.py` | Report (don't delete!) files older than N days |

**Suggested time: 60 minutes**
