def fill_box(barcode, p):
    boxes = [None] * p

    for j in range(len(barcode)):
        color = barcode[j]

        if color == '?':
            continue

        k = j % p
        if boxes[k] is None:
            boxes[k] = color
        elif boxes[k] != color:
            return "CLASH"

    return boxes


def num_of_ins(barcode):
    for p in range(1, len(barcode) + 1):
        result = fill_box(barcode, p)
        if result != "CLASH":
            return p
