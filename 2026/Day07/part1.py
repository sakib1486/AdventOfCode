def part1(coords, rules):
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
