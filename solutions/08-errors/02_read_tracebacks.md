# Exercise 08.2: read the tracebacks (answers)

1. **TypeError**, report.py line 12. `row["size"]` is a string (probably from a CSV).
   Convert it: `total = total + int(row["size"])`.
2. **KeyError**, users.py line 8. The dict has no key `"e-mail"`: check the real key name
   (probably `"email"`), or use `user.get("email", "")`.
3. **ValueError**, raised in `parse_days` (cleanup.py line 5), called from `main` (line 16),
   called from line 20. Read from the bottom: the argument was `"30d"`, not a number. Pass
   `30`, or catch the `ValueError` and print a helpful usage message.
4. **FileNotFoundError**, load.py line 3. The relative path is resolved from the current
   folder, not the script's folder. Run from the right folder, or build the path from
   `Path(__file__).parent`.
5. **IndexError**, top.py line 9. The list has fewer than 4 items. Check `len(hosts)`, or
   loop over the list instead of using a fixed index.
