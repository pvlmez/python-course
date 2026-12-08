# Exercise E.2: timestamped backups with rotation (solution)
# Run from the repository root:  python solutions/opt-e-system/02_backup_logs.py

import json
import shutil
from datetime import datetime
from pathlib import Path

CONFIG_FILE = Path(__file__).resolve().parent / "backup_config.json"

config = json.loads(CONFIG_FILE.read_text(encoding="utf-8"))
source = Path(config["source"])
destination = Path(config["destination"])
keep_last = config["keep_last"]

if not source.is_dir():
    raise SystemExit(f"Source folder not found: {source}")

destination.mkdir(parents=True, exist_ok=True)

# 1. Create the archive. Seconds in the name so two runs in a minute don't clash.
stamp = datetime.now().strftime("%Y%m%d_%H%M%S")
archive = shutil.make_archive(str(destination / f"{source.name}_{stamp}"), "zip", source)
print(f"Created {archive} ({Path(archive).stat().st_size:,} bytes)")

# 2. Rotation: keep only the newest N archives.
#    The timestamp format sorts correctly as text, so sorted() is oldest first.
backups = sorted(destination.glob(f"{source.name}_*.zip"))
to_delete = backups[:-keep_last] if len(backups) > keep_last else []
for old in to_delete:
    old.unlink()
    print(f"Deleted old backup {old.name}")

print(f"{len(backups) - len(to_delete)} backup(s) kept in {destination}")
