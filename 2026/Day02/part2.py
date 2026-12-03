from collections import Counter
def part2(program):
    def dist(a, b):
        return ((waypoints[b] - waypoints[a] - 1) % 6) + 1
    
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

    chars = Counter(program)
    for i in range(len(program)):
        c = max((ch for ch in chars if chars[ch] > 0), key=lambda ch: dist(curr, ch))
        d += dist(curr, c)
        chars[c] -= 1
        curr = c

    return d
