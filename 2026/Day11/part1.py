def update(instruction, acc):
    if instruction[3] == '+':
        acc = acc + int(instruction[4])
    else:
        acc = int(instruction[2]) - acc

    return acc

def part1(lines):
    acc = 2026

    for instruction in lines:
        n = len(instruction)

        if n == 5:
            acc = update(instruction, acc)
        else:
            sign = instruction[n - 2]
            c = int(instruction[n - 1])

            if sign == '<':
                if acc < c:
                    acc = update(instruction, acc)
            elif sign == '>':
                if acc > c:
                    acc = update(instruction, acc)
            else:
                continue

    return acc
