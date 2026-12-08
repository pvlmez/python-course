# Exercise 08.2: read the tracebacks

For each traceback, write: **type**, **where** (file and line), **likely fix**.

## 1
```
Traceback (most recent call last):
  File "C:\scripts\report.py", line 12, in <module>
    total = total + row["size"]
TypeError: unsupported operand type(s) for +: 'int' and 'str'
```

## 2
```
Traceback (most recent call last):
  File "C:\scripts\users.py", line 8, in <module>
    print(user["e-mail"])
KeyError: 'e-mail'
```

## 3
```
Traceback (most recent call last):
  File "C:\scripts\cleanup.py", line 20, in <module>
    main()
  File "C:\scripts\cleanup.py", line 16, in main
    days = parse_days(sys.argv[1])
  File "C:\scripts\cleanup.py", line 5, in parse_days
    return int(text)
ValueError: invalid literal for int() with base 10: '30d'
```

## 4
```
Traceback (most recent call last):
  File "C:\scripts\load.py", line 3, in <module>
    with open("servers.csv") as f:
FileNotFoundError: [Errno 2] No such file or directory: 'servers.csv'
```

## 5
```
Traceback (most recent call last):
  File "C:\scripts\top.py", line 9, in <module>
    print(hosts[3])
IndexError: list index out of range
```
