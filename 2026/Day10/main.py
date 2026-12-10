from pathlib import Path

from part1 import part1
from part2 import part2


def main():
    input_path = Path(__file__).parent / "input.txt"
    with open(input_path) as fp:
        # regions are separated by a blank line; each region is a list of row strings
        regions = [block.splitlines() for block in fp.read().strip().split("\n\n")]

    result1 = part1(regions)
    print(result1)

    result2 = part2(regions)
    print(result2)


if __name__ == "__main__":
    main()
