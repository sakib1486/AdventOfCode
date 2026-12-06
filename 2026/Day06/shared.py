def distances(light_grid, corner):
    d = { corner: 0 }
    todo = [corner]

    while todo:
        light = todo.pop(0) # popping the oldest entry in todo list

        # distance update for the neighboring lights if not already seen
        for l in light_grid[light]:
            if l not in d:
                d[l] = d[light] + 1
                todo.append(l)

    return d

def orientations(r, c, s):
    return [
        (r, c), (r, s - c), (s - r, c), (s - r, s - c),
        (c, r), (c, s - r), (s - c, r), (s - c, s - r),
    ]