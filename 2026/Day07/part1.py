"""
Day 7, Part 1: find the SHOVEL.

Each line is read as a recipe for the name on its left:

    "A is at 10,20"          ->  A is known
    "B is +1,-2 from A"      ->  B = A + (1, -2)
    "C is between A and B"   ->  C = halfway between A and B

Starting from SHOVEL, locate() asks for the names its recipe mentions, those
ask for theirs, and so on until it reaches names that are already known.
Lines that SHOVEL does not depend on are never looked at.
"""


def read_rules(lines):
    coords = {}     # name -> (x, y), already known
    rules = {}      # name -> how to work it out

    for line in lines:
        words = line.strip().split()
        name = words[0]

        if words[2] == "at":
            x, y = words[3].split(',')
            coords[name] = (int(x), int(y))

        elif words[2] == "between":
            rules[name] = ("between", words[3], words[5])

        else:
            dx, dy = words[2].split(',')
            rules[name] = ("offset", int(dx), int(dy), words[4])

    return coords, rules


def part1(lines):
    coords, rules = read_rules(lines)

    def locate(name):
        if name in coords:
            return coords[name]

        rule = rules[name]

        if rule[0] == "offset":
            base_x, base_y = locate(rule[3])
            result = (base_x + rule[1], base_y + rule[2])

        else:
            x1, y1 = locate(rule[1])
            x2, y2 = locate(rule[2])
            result = ((x1 + x2) / 2, (y1 + y2) / 2)
        coords[name] = result
        return result

    shovel = locate('SHOVEL')
    return shovel
