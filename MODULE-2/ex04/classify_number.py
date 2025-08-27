import sys


def is_positive(x: int) -> bool:
    """return a boolean (true for 1 > or false 0 <)from an int"""
    return x > 0


if __name__ == "__main__":
    y = int(sys.argv[1])
    print(is_positive(y))
