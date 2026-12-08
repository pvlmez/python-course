# Exercise 09: Modules, the standard library and pip

**Suggested time: 50 minutes**

## 01_stdlib_tour.py
Print a short "about this machine" report using `platform`, `getpass` and `sys`, then use
`random`, `statistics` and `math` on a list of response times.

## 02_dates.py
Read `data/users.csv` with the provided code. Using `TODAY` (fixed so everyone gets the same
answers), print each user's days since last login, list users not seen for 30+ days (watch out for users who have never logged in), and
print the cutoff date in two formats.

## 03_my_module/
`report.py` contains two network helper functions and a script that uses them. Move the two
functions into a new file `netutils.py` in the same folder, then import them in `report.py`
with `from netutils import ...`. Run `report.py`: the output must not change.

**Stretch:** in a Python prompt started in that folder, try `import netutils` then
`help(netutils)`.

## 04_main_guard.py
`04_main_guard.py` imports `tools_no_guard.py`. Run it: notice the extra output. Fix
`tools_no_guard.py` by moving its script code into `main()` called under
`if __name__ == "__main__":`. Run both files again.

## 05_venv_pip.md
Step-by-step terminal practice: create a second venv, install a package, freeze it to
`requirements.txt`, delete the venv and rebuild it from the file.
