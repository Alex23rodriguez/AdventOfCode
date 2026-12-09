# %% imports
import sys

sys.path.append("../..")
import json
import operator as op
import re
from collections import Counter, defaultdict
from copy import deepcopy
from functools import cmp_to_key, lru_cache, partial, reduce
from itertools import accumulate, combinations, combinations_with_replacement, permutations, zip_longest
from pathlib import Path
from pprint import pprint

from more_itertools import (
    bucket,
    chunked,
    distinct_combinations,
    distinct_permutations,
    distribute,
    locate,
    sliced,
    split_at,
    split_into,
    split_when,
    windowed,
)

from algs import dijkstra, floyd_warshall
from graph_utils import iden_cross
from grid_utils import get_adjacent, get_from_grid, hgrow, vgrow, walk_from, transpose, print_grid, rotate_clockwise
from util import timed

# %% read files
n = 1
raw_tests = []
while (path := Path(f"test{n}.txt")).exists():
    raw_tests.append(path.read_text().splitlines())
    print(f"read {len(raw_tests[-1])} test lines")
    n += 1

raw_input = Path("input.txt").read_text().splitlines()
print(f"read {len(raw_input)} lines")


# %% parse input
def parse_input(input: list[str]):
    return [list(line) for line in input]


TEST_INPUTS = [parse_input(lines) for lines in raw_tests]
MAIN_INPUT = parse_input(raw_input)

# %%
grid = MAIN_INPUT

# %%

print_grid(grid, padding=0)

# %%
unknown = [v[0] for v in get_from_grid(grid, lambda x: x == ".")]

# %%
assert len(grid) == len(grid[0])
n = len(grid)


# %%
def try_fill(coord):
    i, j = coord
    dirs = {}
    if i != 0:
        dirs["u"] = grid[i - 1][j]
    if i != n - 1:
        dirs["d"] = grid[i + 1][j]
    if j != 0:
        dirs["l"] = grid[i][j - 1]
    if j != n - 1:
        dirs["r"] = grid[i][j + 1]

    return try_fill_connected(coord, dirs) | try_fill_escapes(coord, dirs)


def try_fill_connected(coord, dirs):
    i, j = coord

    # t = grid[i][j]
    # grid[i][j] = "X"
    # print_grid(grid, padding=0)
    # grid[i][j] = t

    # can connect
    u = dirs.get("u") in ["F", "7", "|"]
    d = dirs.get("d") in ["L", "J", "|"]
    l = dirs.get("l") in ["F", "L", "-"]
    r = dirs.get("r") in ["7", "J", "-"]
    # print(coord, [u, d, l, r])

    for (x, y), fill in [((u, r), "L"), ((u, d), "|"), ((u, l), "J"), ((r, d), "F"), ((r, l), "-"), ((d, l), "7")]:
        if x and y:
            grid[i][j] = fill
            return True
    return False


def try_fill_escapes(coord, dirs):
    i, j = coord

    # cannot connect
    u = dirs.get("u") in [None, "#", "-", "L", "J"]
    d = dirs.get("d") in [None, "#", "-", "F", "7"]
    l = dirs.get("l") in [None, "#", "|", "J", "7"]
    r = dirs.get("r") in [None, "#", "|", "L", "F"]

    for (x, y), fill in [((u, r), "7"), ((u, d), "-"), ((u, l), "F"), ((r, d), "J"), ((r, l), "|"), ((d, l), "L")]:
        if x and y:
            grid[i][j] = fill
            return True
    return False


# %%
def calculate_total(grid):
    base = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
    total = 0
    for i, row in enumerate(grid):
        for j, c in enumerate(row):
            if c in base:
                total += base[c] * (1 + i + j * 1000)
    return total


# %%
with timed():
    while True:
        added = set()
        for u in unknown:
            filled = try_fill(u)
            if filled:
                added.add(u)

        if not added:
            break

        for u in added:
            unknown.remove(u)

    print_grid(grid, padding=0)

    print(calculate_total(grid))

# %%
# %% PART 2
# %%
