# Exercise 02: Strings

**Suggested time: 50 minutes**

## 01_hostname_cleanup.py
Start with the messy value `"  Prod-Web01.Corp.Example.COM  \n"` and print:

```text
FQDN:        prod-web01.corp.example.com
Short name:  PROD-WEB01
Domain:      corp.example.com
Environment: PROD
```

Useful: `strip()`, `lower()`, `upper()`, `split()`, `partition()`, indexing.

**Stretch:** get the role (`WEB`) and the server number as an `int` (`1`).

## 02_slicing.py
Use **only slicing** (no `split`) to pull parts out of fixed-format values:

- serial `"DL-2026-0451-NL"`: the year `2026`, the number `0451`, the country `NL`
- timestamp `"2026-11-03 08:15:42"`: the date, the time, the hour
- the last two bytes of a MAC address `"00:1A:2B:3C:4D:5E"`, i.e. `4D:5E`

**Stretch:** print the serial reversed, and every second character of the MAC address.

## 03_ip_parts.py
For `ip = "10.30.2.227"`:
1. Split it into its four parts and print them
2. Print the first part as an `int` plus 1
3. Check that every part is all digits (`isdigit`) and print `True`/`False`
4. Build the /24 network address `"10.30.2.0"` by joining the first three parts with `".0"` at the end
5. Rebuild the address with dashes: `"10-30-2-227"`

**Stretch:** pad every part to three digits: `"010.030.002.227"` (hint: `str.zfill` or `f"{n:03}"`).

## 04_report_line.py
Print this aligned table using f-strings with width, alignment, thousands separators
and percentages:

```text
Host            Total GB   Free GB  Free %
------------------------------------------
PROD-WEB01         500.0      87.7   17.5%
PROD-DB02        2,048.0   1,204.2   58.8%
TEST-APP03          50.0       2.1    4.2%
```

**Stretch:** centre a title above the table in 42 characters: `f"{'Disk report':^42}"`.

## 05_username.py
For each of three full names, build a username and an email address:

| Full name | Username | Email |
|---|---|---|
| `"  anna SMITH "` | `asmith` | `anna.smith@example.com` |
| `"Jean-Luc  Picard"` | `jpicard` | `jean-luc.picard@example.com` |
| `"o'brien miles"` | ? | ? |

Rule: username = first letter of the first name + the whole last name, lower case,
letters only. The third row is the full name in the "wrong" order: just apply the rule and
see what happens. (Real data is messy!)

**Stretch:** remove anything that isn't a letter from the username with a comprehension or
a loop... or wait until modules 05 and 06 and come back.
