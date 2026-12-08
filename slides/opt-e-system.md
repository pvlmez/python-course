---
marp: true
theme: default
paginate: true
header: "Python for IT Automation"
footer: "Optional E: Working with the system"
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

# Optional module E
## Working with the system

Commands, archives, config and environment

---

# Running commands: subprocess

```python
import subprocess

result = subprocess.run(
    ["ping", "-n", "1", "8.8.8.8"],    # Windows ping: -n count
    capture_output=True, text=True,
)
result.returncode     # 0 = reachable
result.stdout         # the text ping printed
```

Pass the command as a **list**: no quoting headaches, no shell injection.

---

# PowerShell from Python

```python
result = subprocess.run(
    ["powershell", "-NoProfile", "-Command",
     "Get-Service | Where-Object Status -eq 'Stopped' | Select-Object -First 5 Name"],
    capture_output=True, text=True,
)
print(result.stdout)
```

`check=True` raises `CalledProcessError` if the command fails:

```python
subprocess.run(["ipconfig", "/flushdns"], check=True)
```

Use a `timeout=30` so a hung command doesn't hang your script.

---

# Zip archives: shutil and zipfile

```python
import shutil
from datetime import datetime

stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
archive = shutil.make_archive(f"output/logs_backup_{stamp}", "zip", "data/logs")
print(archive)     # output/logs_backup_20261208_154501.zip
```

More control:

```python
import zipfile

with zipfile.ZipFile("output/errors.zip", "w", zipfile.ZIP_DEFLATED) as z:
    for p in Path("data/logs").glob("*.log"):
        z.write(p, arcname=p.name)
```

---

# JSON: config files and APIs

```json
{
  "source": "data/logs",
  "destination": "output/backups",
  "keep_last": 5
}
```

```python
import json

config = json.loads(Path("config.json").read_text(encoding="utf-8"))
config["keep_last"]          # 5  (JSON becomes dicts and lists)

Path("out.json").write_text(json.dumps(data, indent=2), encoding="utf-8")
```

Settings in a config file mean nobody edits the code to change them.

---

# Environment variables and secrets

```python
import os

os.environ["USERNAME"]                    # your Windows login
os.environ["COMPUTERNAME"]
os.environ.get("SMTP_PASSWORD")           # None if not set
```

Set one for the current PowerShell session:

```powershell
$env:SMTP_PASSWORD = "..."
```

**Never** put passwords in your script or commit them to Git.
Use environment variables, Windows Credential Manager (`keyring` package) or a vault.

---

# Calling a web API

The `requests` package (`pip install requests`):

```python
import requests

r = requests.get("https://api.github.com/repos/python/cpython", timeout=10)
r.raise_for_status()          # error if not 2xx
data = r.json()               # dict
print(data["stargazers_count"])
```

Most modern IT tools (ticketing, monitoring, cloud) have a REST API that works like this.

---

# Exercise E

Folder: `exercises/opt-e-system/`

| File | Task |
|---|---|
| `01_ping_sweep.py` | Ping a list of hosts and report which respond |
| `02_backup_logs.py` | Zip a folder with a timestamp, keep only the newest N (config in JSON) |

**Suggested time: 40 minutes**

