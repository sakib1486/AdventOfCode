def undo(instruction, ranges):
    result = []
    for (lo, hi) in ranges:
        if instruction[3] == '+':
            X = int(instruction[4])
            result.append((lo - X, hi - X))
        else:
            X = int(instruction[2])
            result.append((X - hi, X - lo))

    return result

def at_most(ranges, top):
    result = []
    for (lo, hi) in ranges:
        if lo <= top:
            result.append((lo, min(hi, top)))

    return result

def at_least(ranges, bottom):
    result = []
    for (lo, hi) in ranges:
        if hi >= bottom:
            result.append((max(lo, bottom), hi))

    return result

def join(ranges):
    result = []
    for (lo, hi) in sorted(ranges):
        if result and lo <= result[-1][1] + 1:
            # this range touches or overlaps the last one: stretch the last one
            last_lo, last_hi = result[-1]
            result[-1] = (last_lo, max(last_hi, hi))
        else:
            # there is a gap: start a new range
            result.append((lo, hi))

    return result

def part2(lines):

    ranges = [(2026, 2026)]

    for instruction in lines:
        before = undo(instruction, ranges)

        if len(instruction) == 5:
            ranges = before
        else:
            Y = int(instruction[8])
            if instruction[7] == '<':
                ran = at_most(before, Y - 1)
                skipped = at_least(ranges, Y)
            else:
                ran = at_least(before, Y + 1)
                skipped = at_most(ranges, Y)

            ranges = ran + skipped

        ranges = join(ranges)
    
    return sum(hi - lo + 1 for lo, hi in ranges)
