import sys

if __name__ == "__main__":
    print("São maiusculas?", str.isupper(sys.argv[1]))
    print("É numérico?", str.isdigit(sys.argv[1]))
    print("É ascii?", str.isascii(sys.argv[1]))
    print("É alfanumérico?", str.isalnum(sys.argv[1]))
