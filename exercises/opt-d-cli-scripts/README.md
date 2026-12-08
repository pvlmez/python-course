# Optional exercise D: Command-line scripts

**Suggested time: 45 minutes**

## stale_accounts.py

Turn the stale accounts report from Optional exercise A.1 (your version, or the solution) into a tool someone else could run. The starter
file has the structure. Fill in the TODOs so that:

```powershell
python exercises/opt-d-cli-scripts/stale_accounts.py --help
python exercises/opt-d-cli-scripts/stale_accounts.py data/users.csv --today 2026-12-07
python exercises/opt-d-cli-scripts/stale_accounts.py data/users.csv --days 30 --today 2026-12-07 -v
python exercises/opt-d-cli-scripts/stale_accounts.py missing.csv
echo $LASTEXITCODE
```

Requirements:
- `csv_file` positional argument; `--days` (default 90); `--output`; `--today`; `-v/--verbose`
- Logs to the screen **and** to `output/stale_accounts.log` next to the script, with timestamps
- `-v` shows DEBUG messages (one per user checked)
- Logs a WARNING for each enabled account that never logged in
- Exit code `0` on success, `1` if the CSV file does not exist, `3` if the output can't be
  written (try it with the report open in Excel!)

**Stretch**
- Add `--dry-run`: log what would be written, but don't write the file.
- Add an `--email-to` argument that only *logs* "Would email report to ...". (Sending
  email for real needs an SMTP server; see the instructor if you want to try.)
