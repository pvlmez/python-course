# Setup (Windows 11)

Please do this **before the course starts**. It takes about 15 minutes.

## 1. Check Python

Open **PowerShell** (Start menu, type `PowerShell`) and run:

```powershell
python --version
```

You should see `Python 3.11` or newer (3.12 or 3.13 is ideal).

- If the Microsoft Store opens instead, Python is not installed properly. Install it from
  <https://www.python.org/downloads/windows/> and **tick "Add python.exe to PATH"** on the
  first screen of the installer.
- If `python` does not work but `py --version` does, use `py` everywhere this course says
  `python`. (`py` is the Windows Python launcher.)

## 2. Check VS Code

Open VS Code and install these extensions (Extensions icon on the left, or `Ctrl+Shift+X`):

- **Python** (by Microsoft), which also installs Pylance


## 3. Get the course files

Either download the ZIP your trainer sent and extract it to a simple path such as
`C:\Users\<you>\python-course`, or clone it with Git:

```powershell
cd $HOME
git clone <repo-url> python-course
```

Avoid OneDrive-synced folders if you can (Desktop and Documents are often synced). Sync
can lock files while scripts are running.

## 4. Open the folder in VS Code

`File > Open Folder...` and pick the `python-course` folder (the one that contains
`README.md`). Trust the folder when asked.

Open a terminal inside VS Code with `` Ctrl+` `` (backtick). It opens in the course folder.

## 5. Create a virtual environment and install packages

In the VS Code terminal:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
```

Your prompt should now start with `(.venv)`.

If activation fails with *"running scripts is disabled on this system"*, run this once and
then try activating again:

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

If your company policy blocks that, use **Command Prompt** instead of PowerShell
(`.venv\Scripts\activate.bat`) or tell your trainer.

Then tell VS Code to use this environment: `Ctrl+Shift+P` > **Python: Select Interpreter** >
pick the one that shows `.venv`.

## 6. Run the setup check

```powershell
python setup/check_setup.py
```

Every line should say `OK`.

## 7. Prepare the sample data

```powershell
python data/make_sample_data.py
```

This rebuilds the practice files in `data/` (and sets realistic file dates that one exercise
needs). You are ready.

## Behind a corporate proxy?

If `pip install` times out, your network may need a proxy. Ask your IT team for the proxy
address, then:

```powershell
python -m pip install --proxy http://proxy.example.com:8080 -r requirements.txt
```
