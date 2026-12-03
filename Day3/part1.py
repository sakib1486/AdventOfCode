def part1(trees):
    # TODO: solve part 1
    sqs = 0
    largest = max(max(r, c) for r, c in trees)

    for r, c in trees:
        for s in range(1, largest + 1):
            if (r, c + s) in trees and (r + s, c) in trees and (r + s, c + s) in trees:
                sqs += 1

    return sqs
