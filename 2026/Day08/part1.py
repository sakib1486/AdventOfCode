"""
Day 8, Part 1: build the string and read the password.

Step N copies the N letters that start at the Nth letter, reversed, onto the
end of the string. The string is extended step by step until it is long
enough to contain the password, which is then sliced out.

The puzzle counts letters from 1 and Python from 0, so "N letters starting at
the Nth" is s[N-1 : 2*N-1].
"""


def part1(seed, start, length):
    s = seed
    N = 1
    last_needed = start + length - 1

    while len(s) < last_needed:
        block = s[N-1 : 2*N - 1]
        s = s + block[::-1]
        N = N + 1

    return s[start - 1 : start - 1  + length]
