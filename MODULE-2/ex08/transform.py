import sys


def square_even_numbers(lt: list[int]) -> list[int]:
    """get a list and return a new list -> this list will only have even numbers squared"""
    new_lt = []
    for i in lt:
        if i % 2 == 0:
            new_lt.append(i * i)
        else:
            continue
    new_lt = [i * i for i in lt if i % 2 == 0]
    return new_lt


if __name__ == "__main__":
    lt = list(map(int, sys.argv[1].split(" ")))
    print(square_even_numbers(lt))
