def part1(program):
    waypoints = {
        'r': 1,
        'o': 2,
        'y': 3,
        'g': 4,
        'b': 5,
        'v': 6
    }
    d = 0
    curr = 'r'
    for c in program:
        d += ((waypoints[c] - waypoints[curr] - 1) % 6) + 1
        curr = c

    return d
