import sys


def downcase_it(string: str) -> str:
    """receives a string and returns it in lowercase"""
    return str.lower(string)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(None)
    else:
        for string in sys.argv[1:]:
            print(downcase_it(string))
