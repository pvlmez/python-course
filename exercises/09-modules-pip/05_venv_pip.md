# Exercise 09.5: a second venv

Work in a new empty folder, e.g. `C:\temp\venv-practice`. Open it in a terminal.

1. Create a venv: `python -m venv .venv`
2. Activate it: `.venv\Scripts\Activate.ps1` (the prompt now starts with `(.venv)`)
3. Check which Python runs: `python -c "import sys; print(sys.executable)"`
4. Install a package: `python -m pip install requests`
5. List what is installed: `python -m pip list` (why are there more packages than one?)
6. Record it: `python -m pip freeze > requirements.txt`, then open the file
7. Leave the venv: `deactivate`. Run step 3 again: what changed?
8. Delete the venv folder: `Remove-Item -Recurse -Force .venv`
9. Rebuild: repeat steps 1–2, then `python -m pip install -r requirements.txt`
10. Check: `python -c "import requests; print(requests.__version__)"`

**Questions to answer**
- Where does a package get installed when the venv is active? When it isn't?
- Why is `requirements.txt` committed to a repository but `.venv` is not?
