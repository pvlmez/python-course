# Exercise 07.4: scope puzzles (solution)

# Puzzle 1 -> 10. Assigning count inside bump() creates a NEW local name;
# the global count is untouched.
count = 10

def bump():
    count = 99
    return count

bump()
print("1:", count)


# Puzzle 2 -> NameError. items only exists while make_list() runs; the caller
# must keep the RETURNED value: items = make_list()
def make_list():
    items = ["a"]
    return items

items = make_list()
print("2:", items)


# Puzzle 3 -> ['WEB01', 'DB02']. lst and servers refer to the same list,
# and append changes that list.
servers = ["WEB01"]

def add(lst):
    lst.append("DB02")

add(servers)
print("3:", servers)


# Puzzle 4 -> ['WEB01']. lst = [...] only moves the local name to a new list;
# the caller's list is unchanged (and the returned list was ignored).
def replace(lst):
    lst = ["NEW"]
    return lst

servers = ["WEB01"]
replace(servers)
print("4:", servers)


# Puzzle 5 -> ['a', 'b']. The default list is created once, when def runs,
# and shared by every call. Use seen=None and create the list inside.
def remember(item, seen=[]):
    seen.append(item)
    return seen

remember("a")
print("5:", remember("b"))
