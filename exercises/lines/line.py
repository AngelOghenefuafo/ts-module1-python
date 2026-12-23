import os
import sys


def get_target_file(argv):
    if len(argv) < 2:
        sys.exit("Too few command-line arguments")
    if len(argv) > 2:
        sys.exit("Too many command-line arguments")
    path = argv[1]
    if not path.lower().endswith(".py"):
        sys.exit("Not a Python file")
    if not os.path.isfile(path):
        sys.exit("File does not exist")
    return path


def count_code_lines(filepath):
    count = 0
    with open(filepath, mode="r", encoding="utf-8") as file:
        for line in file:
            stripped = line.lstrip()
            if not stripped or stripped.startswith("#"):
                continue
            count += 1
    return count


def main():
    filepath = get_target_file(sys.argv)
    print(count_code_lines(filepath))


if __name__ == "__main__":
    main()

