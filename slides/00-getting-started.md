---
marp: true
theme: default
paginate: true
header: "Python for IT Automation"
footer: "00 Getting started"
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

# Python for IT Automation

**Module 00: Getting started**

Your tools, your first script, and how Python runs your code

---

# Welcome

Quick round, 30 seconds each:

- Your name and role
- One repetitive task you would love a script to do for you
- Have you written any code before? In what?

> We'll keep your tasks in mind as examples during the course.

---

# How this course works

- **Core modules (00 to 10):** the Python language, in depth
- **Optional modules (A to E):** applying it to CSV and Excel, logs, databases, command-line tools and system tasks
- Every module: short explanation, live coding, **worked examples**, then **your exercises**
- Exercises have **stretch goals** for fast finishers
- Solutions are in `solutions/`. Try first, then compare.

---

# Ways of working (remote)

- Cameras on if you can, mics muted unless talking
- **Stuck for 3 minutes? Ask.** Chat or unmute, both are fine.
- Errors are normal. We read them together.
- We may share screens or use breakout rooms during exercises

---

# What is Python?

- A general-purpose programming language, first released in 1991
- **Readable**: code looks close to plain English
- **Batteries included**: a large standard library for files, dates, CSV, JSON, zip, email, web...
- **Huge ecosystem**: hundreds of thousands of extra packages on pypi.org
- Runs on Windows, macOS, Linux

Used for automation, data work, web back ends, testing, scientific computing, AI.

---

# What we'll build towards

Scripts that:

- read files and folders, and tidy them up
- clean and summarise data from text, CSV and Excel files
- produce reports
- survive bad input without crashing
- are organised into reusable functions and modules

---

# Your setup

- Windows 11 laptop
- **VS Code** with the **Python** extension (by Microsoft)
- **Python 3.11 or newer**
- This course folder, opened with `File > Open Folder...`

Let's check each part.

---

# How Python runs your code

![w:1000](img/how-python-runs.svg)

---

# The interpreter

- `python` (or `py` on some Windows machines) is a program that **reads and runs** Python code
- It runs a file **from the top to the bottom**, one statement at a time
- When it hits an error it stops and tells you where

```powershell
python --version
Python 3.13.1
```

> `python` opens the Microsoft Store? Python isn't on your PATH. Use `py`, or reinstall Python with **Add python.exe to PATH** ticked.

---

# The REPL: try things instantly

Type `python` in a terminal:

```python
>>> 2 + 2
4
>>> "server" * 3
'serverserverserver'
>>> len("PROD-WEB01")
10
>>> exit()
```

- `>>>` is the prompt: Python is waiting for you
- The value of each expression is shown automatically
- Great for experiments. Nothing is saved.

---

# Scripts: code you keep

A **script** is a text file ending in `.py`.

```python
# hello.py
name = input("What is your name? ")
print(f"Hello {name}, welcome to Python!")
```

Run it from the terminal:

```powershell
python exercises/00-getting-started/hello.py
```

or press **▶ Run Python File** in the top right of VS Code.

---

# The VS Code terminal

- Open it with `` Ctrl+` ``
- It starts in the course folder: the **repository root**
- Run every script from here, so paths like `data/users.csv` work

```powershell
PS C:\Users\you\python-course> python setup/check_setup.py
```

Useful commands: `cd folder` (change folder), `dir` or `ls` (list files), `cls` (clear screen), arrow-up (previous command).

---

# Three building blocks you already saw

```python
print("Disk check complete")        # show something on screen
name = input("Server name? ")       # ask the user, get text back
# a comment: Python ignores everything after #
```

- `print()` can take several values: `print("Free:", 42, "GB")` prints `Free: 42 GB`
- `input()` **always** gives you text, even if the user types a number
- Comments explain **why**, for the next person (often you)

---

# Statements and indentation

Python uses **indentation** to group code. No braces, no `end` keywords.

```python
free_pct = 8
if free_pct < 10:
    print("Low disk space!")     # inside the if: 4 spaces
    print("Raise a ticket")      # also inside
print("Check complete")          # outside: always runs
```

- VS Code inserts 4 spaces when you press Tab
- Don't mix tabs and spaces
- A line ending in `:` starts a block: the next lines must be indented

---

# Errors: Python tells you what's wrong

```python
>>> print("hello"
  File "<stdin>", line 1
    print("hello"
         ^
SyntaxError: '(' was never closed
```

- **SyntaxError**: the code isn't valid Python. Nothing ran.
- Other errors (like `NameError`, `TypeError`) happen **while** the code runs

Read the **last line** first. We'll do a whole module on errors later.

---

# Virtual environments

A **virtual environment** (venv) is a private copy of Python for one project, with its own installed packages.

```powershell
python -m venv .venv                      # create it, once
.\.venv\Scripts\Activate.ps1              # activate it, in each new terminal
python -m pip install -r requirements.txt # install the course packages
```

Your prompt now starts with `(.venv)`.

Then: `Ctrl+Shift+P` > **Python: Select Interpreter** > the one with `.venv`.

Module 09 explains venvs and pip in depth.

---

# If activation is blocked

```text
... cannot be loaded because running scripts is disabled on this system
```

Fix it once for your account:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

Not allowed by policy? Use Command Prompt instead: `.venv\Scripts\activate.bat`

---

# Check your setup

```powershell
python setup/check_setup.py
```

```text
[OK] Python 3.11 or newer (found 3.13.1)
[INFO] Virtual environment: yes
[OK] sqlite3 available (SQLite 3.45.3)
[OK] openpyxl installed (3.1.5)
[OK] Running from the repository root
[OK] Sample data present
```

---

# The course folder

| Folder | What's inside |
|---|---|
| `slides/` | These slides |
| `examples/` | Worked examples we walk through together |
| `exercises/` | Your exercises: a `README.md` and starter files with `# TODO` |
| `solutions/` | One possible solution for every exercise |
| `data/` | Sample files: CSV, Excel, logs, a database, a messy folder |
| `docs/cheatsheet.md` | Python cheat sheet, keep it open |

Broke the sample data? `python data/make_sample_data.py` resets it.

---

# Worked example: a tiny report script

`examples/00-getting-started/disk_check.py`

```python
# A first script: ask for values, calculate, print a result.

server = input("Server name: ")
total_gb = float(input("Disk size in GB: "))
used_gb = float(input("Used space in GB: "))

free_gb = total_gb - used_gb
print("Server:", server)
print("Free space:", free_gb, "GB")
```

Run it, then let's change it together:
1. What happens if you type `abc` for the size?
2. How would you also show the **percentage** free?

---

# Getting help

```python
>>> help(print)          # documentation for anything
>>> help(str.upper)
>>> dir("text")          # everything a value can do
```

- Hover over a name in VS Code to see its documentation
- Official docs: <https://docs.python.org/3/>
- The tutorial: <https://docs.python.org/3/tutorial/>

---

# Exercise 00

Folder: `exercises/00-getting-started/`

| Task | What |
|---|---|
| 1 | Run the setup check until every line says `OK` |
| 2 | Run `hello.py` from the terminal **and** with the ▶ button |
| 3 | Explore the REPL: arithmetic, `len()`, `help()` |
| 4 | Extend `hello.py` to ask for a team name too |
| 5 | Make `disk_check.py` print the percentage free |
| 6 | Break things on purpose and read the errors |

**Suggested time: 25 minutes**
