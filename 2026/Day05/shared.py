from itertools import product

def parse_buttons(text):
    return [button.strip('[]') for button in text.split()]

def valid_presses(buttons, max_len=3):
    allowed_first = {'0->9', '3', '5'}
    valids = []

    for r in range(1, max_len + 1):
        for combo in product(buttons, repeat=r):
            if combo[0] in allowed_first:
                valids.append(combo)
    return valids

def check_length(display):
    return len(display) <= 4


def press(display, key):
    if key == '3':
        return int(str(display) + '3')
    elif key == '5':
        return int(str(display) + '5')
    elif key == '*7':
        return display * 7
    elif key == '*9':
        return display * 9
    elif key == 'bksp':
        return display // 10
    elif key == '/3':
        return display // 3
    elif key == 'oct':
        return int(format(display, 'o'))
    elif key == '1->9':
        return int(str(display).replace('1', '9'))
    elif key == '0->9':
        return int(str(display).replace('0', '9'))

    raise ValueError(f"unknown button: {key}")