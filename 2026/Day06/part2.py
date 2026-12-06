from shared import distances, orientations

def part2(light_grid):
    # figure out four corners
    # two orthogonal corners
    # distances of each light from the two corners
    # step distance

    corners = [i for i in light_grid.keys() if len(light_grid[i]) == 2]
    A = corners[0]
    dA = distances(light_grid, A)
    B = min(corners[1:], key=lambda c: dA[c])
    dB = distances(light_grid, B)
    steps = dA[B]

    # for every light, looking up row and column
    # considering A at (0, 0)

    coords = {}
    for l in light_grid.keys():
        a, b = dA[l], dB[l]

        coords[l] = (
            (a + b - steps) // 2,
            (a - b + steps) // 2
        )

    # tuning for the puzzles orientation
    # we took A and B arbitrarily
    # therefore, need to find the orientation aligning with puzzle
    # we know positions of 1, 2, 3
    # A grid can be laid in 8 orientations
    # We look for the one orientation that fits all three coordinates given
    # Apply that fit to all the other coords we found

    known = { 1: (47, 30),  2: (29, 59),  3: (56, 35) }

    # orientations of each known light
    o1 = orientations(*coords[1], steps)
    o2 = orientations(*coords[2], steps)
    o3 = orientations(*coords[3], steps)

    fit = None
    for k, (t1, t2, t3) in enumerate(zip(o1, o2, o3)):
        # the shift that moves light 1 onto its known position
        shift_x = known[1][0] - t1[0]
        shift_y = known[1][1] - t1[1]

        # with the same shift, lights 2 and 3 must land on theirs
        moved2 = (t2[0] + shift_x, t2[1] + shift_y)
        moved3 = (t3[0] + shift_x, t3[1] + shift_y)

        if moved2 == known[2] and moved3 == known[3]:
            fit = (k, shift_x, shift_y)
            break

    k, shift_x, shift_y = fit
    r, c = coords[2026]
    t = orientations(r, c, steps)[k]
    return (t[0] + shift_x,t[1] + shift_y)
