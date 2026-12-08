# Optional exercise E: Working with the system

**Suggested time: 40 minutes**

## 01_ping_sweep.py
Write `is_up(host)` that pings a host once with `subprocess.run` and returns `True` if it
answers. Then print UP or DOWN for each host in the list, and a count.

- Windows ping: `ping -n 1 -w 1000 <host>` (1 ping, wait 1000 ms)
- Use `capture_output=True, text=True, timeout=5`
- On Windows, "Destination host unreachable" can still give return code 0, so also check
  that `"TTL="` is in the output.

`8.8.8.8` may show DOWN on a company network that blocks outgoing ping. That is fine.

**Stretch:** ping all hosts in parallel with `concurrent.futures.ThreadPoolExecutor` and
`pool.map(is_up, HOSTS)`. Compare how long it takes.

## 02_backup_logs.py
Read the settings from `backup_config.json`, then:
1. Zip the `source` folder into `destination` as `logs_YYYYMMDD_HHMMSS.zip`
   (`shutil.make_archive`)
2. Keep only the newest `keep_last` archives and delete the older ones

Run it 4 or 5 times and watch the old backups disappear. Change `keep_last` in the JSON
file and run it again: no code change needed.

**Stretch:** add `"dry_run": true` to the config and, when it is set, only print which
old backups would be deleted.
