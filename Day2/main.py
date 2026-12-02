from pathlib import Path

from part1 import part1
from part2 import part2


def main():
    input_path = Path(__file__).parent / "input.txt"
    with open(input_path) as f:
        program = f.read().strip()

    result1 = part1(program)
    result2 = part2(program)

    print(result1)
    print(result2)


if __name__ == "__main__":
    main()
