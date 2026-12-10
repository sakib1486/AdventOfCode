from shared import directions

def shortest(grid, start):
    dist = { start : 0 }
    queue = [ start ]

    while queue:
        (r, c) = queue.pop(0)
        if grid[r][c] == 'S':
            return dist[(r, c)]

        for (dr, dc) in directions:
            nr, nc = r + dr, c + dc
            if grid[nr][nc] == '#' or (nr, nc) in dist:
                continue
            dist[(nr, nc)] = dist[(r, c)] + 1
            queue.append((nr, nc))


def part1(regions):
    answer = 1
    for grid in regions:
        total = 0
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == '@':
                    total += shortest(grid, (r, c))

        answer *= total
    
    return answer
