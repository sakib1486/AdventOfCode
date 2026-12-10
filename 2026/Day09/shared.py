directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
# tile symbols to identify it's connection vertices
tiles ={
    '#': [], # obstrcution
    ".": [], # damaged trace, TASK 1st phase: need to figure replacement
    "|": [(-1, 0), (1, 0)], # connect to tiles up & down
    "-": [(0, -1), (0, 1)], # connect to right & left
    "F": [(1, 0), (0, 1)], # connect to right & down
    "J": [(-1, 0), (0, -1)], # connect to left & up
    "7": [(1, 0), (0, -1)], # connet to left & down
    "L": [(-1, 0), (0, 1)] # connect to right & up
}

# base_time in ms
base_time ={
    "|": 2,
    "-": 3,
    "F": 5,
    "J": 13,
    "7": 7,
     "L": 11
}

def off_grid(grid, r, c):
    return r >= len(grid) or r < 0 or c >= len(grid[0]) or c < 0


def look_around(grid, blocked, r, c):
    # step 1: which sides of (r, c) surely connect (yes) and which surely do not (no)
    yes = []
    no = []
    for (dr, dc) in directions:
        nr, nc = r + dr, c + dc

        if off_grid(grid, nr, nc) or grid[nr][nc] == "#":
            no.append((dr, dc))
        elif grid[nr][nc] == '.':
            # PART 2 ONLY: a side between two damaged tiles that was ruled out
            if (r, c, dr, dc) in blocked:
                no.append((dr, dc))
        elif (-dr, -dc) in tiles[grid[nr][nc]]:
            yes.append((dr, dc))
        else:
            no.append((dr, dc))

    return yes, no


def repair(grid, blocked, r, c):
    # off the grid
    if off_grid(grid, r, c):
        return

    if grid[r][c] != ".":
        return

    yes, no = look_around(grid, blocked, r, c)

    # step 2: not enough information yet
    if len(yes) == 2:
        wanted = yes
    elif len(no) == 2:
        wanted = [d for d in directions if d not in no]
    else:
        return

    # find the shape that connects in exactly those two directions
    for symbol, connects in tiles.items():
        if set(connects) == set(wanted):
            grid[r][c] = symbol
            break

    # when this tile is known, call repair in four directions:
    for (dr, dc) in directions:
        repair(grid, blocked, r + dr, c + dc)


def print_time(grid):
    total = 0
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] in base_time:
                total += base_time[grid[r][c]] * (1 + r + 1000 * c)

    return total
