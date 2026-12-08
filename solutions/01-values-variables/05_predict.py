# Exercise 01.5: predict, then run (solution, with explanations)

print(7 / 2)              # 3.5    / always gives a float
print(7 // 2)             # 3      floor division
print(-7 // 2)            # -4     floor rounds DOWN, towards minus infinity
print(7 % 3)              # 1      remainder
print(2 ** 3 ** 2)        # 512    ** works right to left: 2 ** 9
print(10 - 2 * 3)         # 4      * before -
print(0.1 + 0.2 == 0.3)   # False  floats aren't exact
print(int(9.99))          # 9      int() cuts off, it doesn't round
print(round(2.5))         # 2      ties round to the even number
print(3 < 5 < 4)          # False  means 3 < 5 and 5 < 4
print(True + True)        # 2      True counts as 1
print(bool("0"))          # True   any non-empty string is True
