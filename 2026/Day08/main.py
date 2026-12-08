from pathlib import Path

from part1 import part1
from part2 import part2


def main():
    input_path = Path(__file__).parent / "input.txt"
    with open(input_path) as fp:
        lines = fp.read().splitlines()

    # each line looks like "Label: value", so keep what follows the colon
    seed = lines[0].split(':')[1].strip()
    start = int(lines[1].split(':')[1])
    length = int(lines[2].split(':')[1])

    result1 = part1(seed, start, length)
    print(result1)

    result2 = part2(seed, start, length)
    print(result2)


if __name__ == "__main__":
    main()
