# Exercise 09.5: a second venv (answers)

- Step 3 shows a path inside `.venv\Scripts\python.exe`. After `deactivate` (step 7) it shows
  the system Python again.
- Step 5 lists `requests` plus its dependencies (`urllib3`, `idna`, `certifi`,
  `charset-normalizer`) and `pip` itself: pip installs what a package needs.
- With the venv active, packages go into `.venv\Lib\site-packages`, used only by this project.
  Without it, they go into the user's or system Python and affect every script.
- `requirements.txt` is small text and rebuilds the same environment anywhere. `.venv` is large,
  machine-specific (absolute paths, Windows binaries) and can always be recreated, so it is
  left out of version control (add it to `.gitignore`).
