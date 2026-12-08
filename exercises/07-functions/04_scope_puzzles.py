# Exercise 07.4: scope puzzles
# For each puzzle: write your prediction, run, then explain in one sentence.

# Puzzle 1
count = 10

def bump():
    count = 99
    return count

bump()
print("1:", count)          # predict:          explain:


# Puzzle 2
def make_list():
    items = ["a"]
    return items

make_list()
# print("2:", items)        # uncomment: predict:          explain:


# Puzzle 3
servers = ["WEB01"]

def add(lst):
    lst.append("DB02")

add(servers)
print("3:", servers)        # predict:          explain:


# Puzzle 4
def replace(lst):
    lst = ["NEW"]
    return lst

servers = ["WEB01"]
replace(servers)
print("4:", servers)        # predict:          explain:


# Puzzle 5
def remember(item, seen=[]):
    seen.append(item)
    return seen

remember("a")
print("5:", remember("b"))  # predict:          explain:
