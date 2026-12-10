"""
Day 10 part 2: broadcast mode.

Every instruction is sent to ALL robots of a region at once. A robot that would
walk into a crystal (#) stays where it is. We want the fewest instructions after
which every robot stands on a shelter at the same moment.

Approach:
- A "state" is the position of every robot together, as one tuple of (r, c).
- One instruction turns one state into another (see step).
- We search from the start state to a state where everyone is on a shelter,
  always trying the most promising state first (A* search). "Promising" means
  a small value of: steps taken so far + fewest steps that are still needed.

The answer is the product of the regions' results.
"""
from shared import directions
import heapq


# Solo distance from every open tile to the shelter of its own walled area.
# One BFS that starts from all shelters at once: every area has exactly one
# shelter, so each tile gets the distance to its own shelter.
# Returns: {(r, c): steps to the shelter}
def shelter_dist(grid):
    dist = {}
    queue = []

    # every shelter is 0 steps from itself and is a starting point of the search
    for r in range(len(grid)):
        for c in range(len(grid[0])):
            if grid[r][c] == 'S':
                dist[(r, c)] = 0
                queue.append((r, c))

    while queue:
        # take from the front, so tiles are handled nearest first
        (r, c) = queue.pop(0)
        for (dr, dc) in directions:
            nr, nc = r + dr, c + dc

            # skip crystals and tiles that already have a distance
            if grid[nr][nc] == '#' or (nr, nc) in dist:
                continue

            dist[(nr, nc)] = dist[(r, c)] + 1
            queue.append((nr, nc))

    return dist


# The fewest instructions this state could still need: the robot farthest
# from its shelter cannot get home faster than its solo distance.
# 0 means every robot is on a shelter.
def still_needed(dist, state):
    return max(dist[pos] for pos in state)


# Apply one broadcast instruction to all robots.
# Returns: the new state, robots in the same order
def step(grid, state, dr, dc):
    moved = []
    for (r, c) in state:
        if grid[r + dr][c + dc] == '#':
            moved.append((r, c)) # blocked by a crystal, does not move
        else:
            moved.append((r + dr, c + dc))

    # a tuple, not a list, so the state can be used as a dictionary key
    return tuple(moved)


# A* search over states for one region.
# Returns: fewest broadcast instructions until every robot is on a shelter
def fewest_broadcast(grid):
    dist = shelter_dist(grid)

    # the start state: one (r, c) per robot
    start = tuple((r, c) for r in range(len(grid)) for c in range(len(grid[0])) if grid[r][c] == '@')

    best = { start : 0 }  # fewest steps found so far to reach each state

    # entries are (priority, steps, state); priority = steps + still_needed,
    # and heappop always hands back the entry with the smallest priority
    heap = [(still_needed(dist, start), 0, start)]

    while heap:
        (priority, steps, state) = heapq.heappop(heap)

        # an old entry: a shorter way to this state was found after it was pushed
        if steps > best[state]:
            continue

        # every robot is on a shelter
        if still_needed(dist, state) == 0:
            return steps

        # try the four instructions
        for (dr, dc) in directions:
            nxt = step(grid, state, dr, dc)

            # keep it only if this state is new, or this is a shorter way to reach it
            if nxt not in best or steps + 1 < best[nxt]:
                best[nxt] = steps + 1
                heapq.heappush(heap, (steps + 1 + still_needed(dist, nxt), steps + 1, nxt))


def part2(regions):
    # regions are multiplied together, as in part 1
    answer = 1
    for grid in regions:
        answer *= fewest_broadcast(grid)

    return answer
