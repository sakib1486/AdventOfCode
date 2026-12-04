from shared import num_of_ins


def part1(lines):
    total_fewest = 0
    for barcode in lines:
        total_fewest += num_of_ins(barcode)

    return total_fewest
