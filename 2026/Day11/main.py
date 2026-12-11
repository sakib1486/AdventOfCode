from pathlib import Path

from part1 import part1
from part2 import part2


def main():
    input_path = Path(__file__).parent / "input.txt"
    with open(input_path) as fp:
        # one list per line, split on spaces, blank lines skipped
        # e.g. ['acc', '=', 'acc', '+', '48', 'if', 'acc', '<', '460']
        lines = [line.split() for line in fp if line.strip()]

    result1 = part1(lines)
    print(result1)

    result2 = part2(lines[::-1])
    print(result2)


if __name__ == "__main__":
    main()
