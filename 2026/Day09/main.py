from pathlib import Path
from part1 import part1
from part2 import part2


def main():
    input_path = Path(__file__).parent / "input.txt"
    with open(input_path) as fp:
        # one string per row, without the line break; grid[row][col] is one cell
        grid = [line for line in fp.read().splitlines() if line]

    grid = [list(row) for row in grid]
    
    result1 = part1(grid)
    print(result1)

    result2 = part2(grid)
    print(result2)


if __name__ == "__main__":
    main()
