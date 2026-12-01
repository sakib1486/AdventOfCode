from collections import Counter
from math import prod

def part1(numbers):
    #count_of_nums = dict(Counter(numbers).most_common())
    top3 = [num for num, _ in Counter(numbers).most_common(3)]
    res = prod(top3)

    return res
