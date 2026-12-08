# Exercise 09.4 (solution): demo code only runs when this file is run directly.

def gb(num_bytes):
    return num_bytes / 1024 ** 3


def main():
    print("tools demo: 5 GB =", gb(5 * 1024 ** 3), "GB")
    print("tools demo finished")


if __name__ == "__main__":
    main()
