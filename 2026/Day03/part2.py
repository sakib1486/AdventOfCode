def part2(trees):
    sqs = 0
    for r, c in trees:
        for r2, c2 in trees:
            dr, dc = r2 - r, c2 - c
            if dr >= 0 and dc > 0:
                if (r + dc, c - dr) in trees and (r2 + dc, c2 - dr) in trees:
                    sqs += 1
    return sqs
