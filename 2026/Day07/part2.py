"""
Day 7, Part 2: find X.

X is never on the left of a line, and the lines around it cannot be solved one
at a time. So every line is treated as an equation, and all of them are solved
together:

    "A is at 10,20"          ->   A          = (10, 20)
    "B is +1,-2 from A"      ->   B - A      = (1, -2)
    "C is between A and B"   ->  2C - A - B  = (0, 0)

Each name gets a column and each line gets a row:

    A[row, column]  how many of that name the line's equation has
    B[row]          the equation's right-hand side, (x, y)

numpy then finds the values that satisfy every row at once.
"""

import numpy as np

def read_eqns(lines):
    col = {}
    equations = []

    for line in lines:
        words = line.strip().split()
        name = words[0]

        if words[2] == "at":
            x, y = words[3].split(',')
            terms = [(name, 1)]
            right = (int(x), int(y))

        elif words[2] == "between":
            terms = [(name, 2), (words[3], -1), (words[5], -1)]
            right = (0, 0)

        else:
            dx, dy = words[2].split(',')
            terms = [(name, 1), (words[4], -1)]
            right = (int(dx), int(dy))

        equations.append((terms, right))

        # assigning names to column numbers
        for n, _ in terms:
            if n not in col:
                col[n] = len(col)

    return col, equations

def build_matrices(col, equations):
    A = np.zeros((len(equations), len(col)))
    B = np.zeros((len(equations), 2))

    for row, (terms, right) in enumerate(equations):
        for name, amount in terms:
            A[row, col[name]] += amount
        B[row] = right

    return A, B


def part2(lines):
    col, equations = read_eqns(lines)
    A, B = build_matrices(col, equations)

    # solving through Numpy
    solution = np.linalg.lstsq(A, B, rcond=None)[0]

    # solution to X
    x, y = solution[col["X"]]
    return (round(x), round(y))
