# Exercise 05.5: a text menu

servers = ["PROD-WEB01", "PROD-DB02"]

while True:
    print("\n1) list servers   2) add server   3) remove server   q) quit")
    choice = input("Choice: ").strip().lower()

    # TODO: use match (or if/elif) to handle "1", "2", "3", "q" and anything else
    #   1: print the servers, numbered
    #   2: ask for a name; add it (upper case) unless it is already there
    #   3: ask for a name; remove it if it is there, otherwise say so
    #   q: break
    break   # remove this line when you start
