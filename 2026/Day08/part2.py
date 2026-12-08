"""
Day 8, Part 2: read the password without building the string.

The start position is far too large to build the string up to it. But every
letter past the seed is a copy of an earlier letter, so one position can be
followed back, copy by copy, until it lands inside the seed.

With L = len(seed):

    letters added by steps 1..N   =  N * (N + 1) / 2
    step N fills the N positions after  L + (N - 1) * N / 2
    step N copies positions N .. 2N-1 in reverse, so the k-th letter it
    adds came from position  2N - k

Each hop lands near the square root of where it started, so even a huge
position reaches the seed in about six hops.
"""

from math import isqrt
OFFSET = 100000000000000

def letter_traceback(seed, position):
    L = len(seed)

    while position > L:
        m = position - L # how many letters past the seed
        N = isqrt(2 * m) # step that printed this position

        if N * (N + 1) // 2 < m:
            N = N + 1

        before = (N - 1) * N // 2 # letters added by steps 1.....N-1
        k = m - before # this is the k-th letter step N added
        source = 2 * N - k # the position it was copied from

        position = source

    return seed[position - 1]



def part2(seed, start, length):
    start = start + OFFSET
    password = ""

    for p in range (start, start + length):
        password = password + letter_traceback(seed, p)

    return password
