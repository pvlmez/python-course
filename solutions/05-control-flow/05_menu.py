# Exercise 05.5: a text menu (solution)

servers = ["PROD-WEB01", "PROD-DB02"]

while True:
    print("\n1) list servers   2) add server   3) remove server   q) quit")
    choice = input("Choice: ").strip().lower()

    match choice:
        case "1":
            if not servers:
                print("No servers.")
            for number, name in enumerate(servers, start=1):
                print(f"  {number}. {name}")
        case "2":
            name = input("Name to add: ").strip().upper()
            if not name:
                print("Nothing added.")
            elif name in servers:
                print(f"{name} is already in the list.")
            else:
                servers.append(name)
                print(f"Added {name}.")
        case "3":
            name = input("Name to remove: ").strip().upper()
            if name in servers:
                servers.remove(name)
                print(f"Removed {name}.")
            else:
                print(f"{name} is not in the list.")
        case "q":
            print("Bye.")
            break
        case _:
            print(f"Unknown choice: {choice!r}")
