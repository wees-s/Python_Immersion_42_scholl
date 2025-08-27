import sys


def shrink(string: str) -> str:
    """get a string and returns it a truncated in range 8"""
    string = string[0:8:1]
    return string


def enlarge(string: str, x: int) -> str:
    """get a string and returns it enlarged to size 8"""
    remaining = 8 - x
    char = "Z"
    for i in range(remaining):
        string += char
    return string


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(None)
    else:
        for string in sys.argv[1:]:
            x = len(string)
            if x > 8:
                print(shrink(string))
            elif x == 8:
                print(string)
            else:
                print(enlarge(string, x))
