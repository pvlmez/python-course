# Exercise 10: Files and folders

**Suggested time: 60 minutes**

Run everything from the repository root, for example
`python exercises/10-files/01_paths.py`. If you change or break the sample data, rebuild it
with `python data/make_sample_data.py`.

## 01_paths.py
Take paths apart (`name`, `stem`, `suffix`, `parent`) and build new ones with `/`,
`with_suffix` and `with_name`.

## 02_folder_report.py
For `data/messy_downloads`: count the files and total size per extension (files with no
extension count as `(none)`), sorted by size, then list the three largest files.

## 03_find_errors.py
Read every `.log` file in `data/logs` and write every line containing `ERROR` into
`output/all_errors.txt`, each prefixed with its file name. Print how many lines you wrote
from each file.

## 04_organise.py
Sort a **copy** of `messy_downloads` (the script makes the copy in `output/`) into subfolders
by type. Requirements:
- `DRY_RUN = True` only prints what would happen
- never overwrite: if the target exists, add ` (2)`, ` (3)`... to the name
- print a summary: how many files went to each folder

The script puts a `minutes.pdf` in `Documents/` before it starts, as if from an earlier run,
so you can check the no-overwrite rule.

## 05_config_file.py
Read `exercises/10-files/settings.txt` into a dict. Skip blank lines and lines starting with
`#`; split each other line on the **first** `=`; strip spaces; convert whole numbers to `int`
and `true`/`false` to `bool`. Report (don't crash on) lines without `=`.

## 06_old_files.py
List the files in `data/messy_downloads` not modified for more than `DAYS` days, oldest first,
with their age in days and size. **Only report: don't delete anything.**
(The sample data generator gives the files different dates. Rebuild the data if all files
show as new.)

**Stretch:** take `DAYS` from the command line: `python ... 06_old_files.py 90` (`sys.argv`).
