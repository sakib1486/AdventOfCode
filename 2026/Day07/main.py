from pathlib import Path

from part1 import part1
from part2 import part2


def main():
    input_path = Path(__file__).parent / "input.txt"
    with open(input_path) as fp:
        lines = fp.readlines()

    coords = {}
    rules = {}
    for line in lines:
        words = line.strip().split()
        name = words[0]

        if words[2] == "at":
            x, y = words[3].split(',')
            coords[name] = (int(x), int(y))

        elif words[2] == "between":
            rules[name] = ("between", words[3], words[5])

        else:
            dx, dy = words[2].split(',')
            rules[name] = ("offset", int(dx), int(dy), words[4])

    # Results
    result1 = part1(coords, rules)
    print(f"{int(result1[0])},{int(result1[1])}")
    
    result2 = part2(lines)
    print(result2)


if __name__ == "__main__":
    main()
