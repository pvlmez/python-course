# Exercise E.2: timestamped backups with rotation
# Run from the repository root:  python exercises/opt-e-system/02_backup_logs.py

import json
import shutil
from datetime import datetime
from pathlib import Path

CONFIG_FILE = Path(__file__).resolve().parent / "backup_config.json"

# TODO: load CONFIG_FILE with json.loads(...read_text(encoding="utf-8"))
# TODO: source = Path(config["source"]), destination = ..., keep_last = ...

# TODO: create the destination folder

# TODO: make the archive:
#       stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
#       shutil.make_archive(str(destination / f"{source.name}_{stamp}"), "zip", source)

# TODO: list the existing backups, sorted (oldest first, the timestamp sorts as text)
#       and delete all but the newest keep_last
