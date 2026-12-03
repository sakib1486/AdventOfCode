from pathlib import Path
import numpy as np
from part1 import part1
from part2 import part2

def main():
    input_path = Path(__file__).parent / "input.txt"
    with open(input_path) as f:
        numbers = np.loadtxt(input_path, dtype=int)

    result1 = part1(numbers)
    result2 = part2(numbers)

    print(result1)
    print(result2)


if __name__ == "__main__":
    main()
