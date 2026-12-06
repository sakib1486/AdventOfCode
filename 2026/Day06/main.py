from pathlib import Path
from part1 import part1
from part2 import part2


def main():
    input_path = Path(__file__).parent / "input.txt"
    with open(input_path) as fp:
        lines = fp.readlines()

    light_grid = {}

    for line in lines:
        origin, conns = line.strip().split('-')
        origin = int(origin)

        for c in map(int, conns.split(',')):
            light_grid.setdefault(origin, set()).add(c)
            light_grid.setdefault(c, set()).add(origin)

    result1 = part1(light_grid)
    print(result1)

    result2 = part2(light_grid)
    print(f"{result2[0]},{result2[1]}")

if __name__ == "__main__":
    main()
