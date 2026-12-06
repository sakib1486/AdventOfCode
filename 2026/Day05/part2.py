import sys
from shared import check_length, press

sys.setrecursionlimit(20000)
seen = set()

def all_possible(display, buttons):
    seen.add(display)

    for key in buttons:
        t = press(display, key)

        if not check_length(str(t)):
            t = display

        if t not in seen:
            all_possible(t, buttons)


def part2(buttons):
    all_possible(0, buttons)

    return sum(seen)
