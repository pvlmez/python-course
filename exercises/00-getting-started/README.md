# Exercise 00: Getting started

**Suggested time: 25 minutes**

1. **Setup check.** In the VS Code terminal, run the check until every line says `OK`:
   ```powershell
   python setup/check_setup.py
   ```
2. **Two ways to run.** Run `hello.py`
   - in the terminal: `python exercises/00-getting-started/hello.py`
   - with the ▶ **Run Python File** button at the top right of the editor
3. **The REPL.** Type `python` and try these, one at a time. Predict each answer first.
   ```python
   2 + 3 * 4
   10 / 4
   10 // 4
   "ab" * 3
   len("PROD-WEB01")
   help(len)
   ```
   Leave with `exit()`.
4. **Extend `hello.py`** so it also asks for the user's team and prints:
   `Hello Sam from Service Desk, welcome to Python!`
5. **Extend `disk_check.py`** so it also prints the percentage of the disk that is free,
   e.g. `Free: 17.54 %`. (Percentage = free / total × 100.)
6. **Break things on purpose.** In `hello.py`, one at a time, and read each error:
   - remove the closing `)` from the `print` line
   - misspell `print` as `pritn`
   - indent the `print` line by 4 spaces

   For each one: what is the last line of the error? Which line number does it point at?

**Stretch:** make `hello.py` print the greeting in capitals. Hint: try `"hello".upper()` in the REPL.
