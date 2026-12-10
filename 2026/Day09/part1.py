from shared import repair, print_time

def part1(grid):
    # part 1 never rules out a side between two damaged tiles, so this stays empty
    blocked = set()

    # traverse grid cells
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            repair(grid, blocked, r, c)

    return print_time(grid)
