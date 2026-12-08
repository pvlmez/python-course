# Exercise 09.4: this module runs its demo code even when imported.
# TODO: move the demo into main() and call it under if __name__ == "__main__":

def gb(num_bytes):
    return num_bytes / 1024 ** 3


print("tools demo: 5 GB =", gb(5 * 1024 ** 3), "GB")
print("tools demo finished")
