from shared import press, valid_presses


def part1(buttons):
    valid_set_key_presses = valid_presses(buttons, 3)
    s = set()

    for key_set in valid_set_key_presses:
        display = 0
        for key in key_set:
            display = press(display, key)

        s.add(display)

    return sum(s)
