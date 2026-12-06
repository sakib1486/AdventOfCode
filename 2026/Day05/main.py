from pathlib import Path
from part1 import part1
from part2 import part2
from shared import parse_buttons


def main():
    input_path = Path(__file__).parent / "input.txt"
    with open(input_path) as fp:
        buttons = parse_buttons(fp.read())

    result1 = part1(buttons)
    print(result1)

    result2 = part2(buttons)
    print(result2)


if __name__ == "__main__":
    main()
