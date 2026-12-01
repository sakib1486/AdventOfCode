from collections import Counter
from math import prod

def part2(numbers):
    bottom3 = [num for num, _ in Counter(numbers).most_common()[:-4:-1]]
    res = prod(bottom3)
    
    return res
