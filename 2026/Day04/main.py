from pathlib import Path
from part1 import part1
from part2 import part2

def main():
    input_path = Path(__file__).parent / "input.txt"
    with open(input_path) as fp:
        lines = fp.read().split('\n')
    
    result1 = part1(lines)
    result2 = part2(lines)

    print(result1)
    print(result2)


if __name__ == "__main__":
    main()
