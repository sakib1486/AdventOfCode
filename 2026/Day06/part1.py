from shared import distances

def part1(light_grid):
    middle = None
    # figure out four corners
    corners = [i for i in light_grid.keys() if len(light_grid[i]) == 2]

    # distances from each corner
    d1, d2, d3, d4 = distances(light_grid, corners[0]), distances(light_grid, corners[1]), distances(light_grid, corners[2]), distances(light_grid, corners[3])

    # figuring out the node whose distance is equal to all four corners, should be middle
    for key in set(d1.keys()) & set(d2.keys()) & set(d3.keys()) & set(d4.keys()):
        if (d1[key] == d2[key] and
            d1[key] == d3[key] and
            d1[key] == d4[key]):
            middle = key
    return middle
