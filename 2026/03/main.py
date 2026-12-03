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
from math import dist, comb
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

from tqdm import tqdm

from algs import dijkstra, floyd_warshall
from graph_utils import iden_cross
from grid_utils import get_adjacent, get_from_grid, hgrow, vgrow, walk_from
from util import timed

# %% read files
test_txt = Path("test.txt").read_text()
test_lines = test_txt.splitlines()
print(f"read {len(test_lines)} test lines")
input_txt = Path("input.txt").read_text()
input_lines = input_txt.splitlines()
print(f"read {len(input_lines)} lines")


# %% parse input
def parse_input(input: list[str]):
    return input


TEST_INPUT = parse_input(test_lines)
MAIN_INPUT = parse_input(input_lines)

# %%
TEST2 = """#...#..
.......
..#...#
.......
#...#..
.......
..#...#""".splitlines()
TEST5 = """#.#.#
.....
#.#.#
.....
#.#.#""".splitlines()
TEST30 = """#####
#####
#####
#####
#####""".splitlines()
# %%
start = MAIN_INPUT

print(start)

# %%
n = len(start[0])
print("n", n)
trees = {a for a, _ in get_from_grid(start, lambda x: x == "#")}

# %%
total = 0
for i in range(n - 1):
    for j in range(n - 1):
        for s in range(1, n - max(i, j)):
            # print(i, j, s)
            if all(coord in trees for coord in [(i, j), (i, j + s), (i + s, j), (i + s, j + s)]):
                # print(i, j)
                # print("FOUND")
                # print([(i, j), (i, j + s), (i + s, j), (i + s, j + s)])
                total += 1
print(total)

# %%
# %% PART 2
# %%
print("PART 2")

# %%
TEST1 = """#...#
.....
.....
.....
#...#""".splitlines()
TEST2 = """.#...
....#
.....
#....
...#.""".splitlines()

TEST3 = """#..#..#
.......
.......
#..#..#
.......
.......
#..#..#
""".splitlines()

start = MAIN_INPUT

# %%
trees = {a for a, _ in get_from_grid(start, lambda x: x == "#")}
print("trees", len(trees))

# %%
sorted_trees = list(sorted(trees))

total = 0
for (i1, j1), (i2, j2) in combinations(sorted_trees, 2):
    # i2 is always >= i1

    # print((i1, j1), (i2, j2))

    di = i2 - i1
    dj = j2 - j1
    # print(di, dj)

    if ((i1 + dj, j1 - di)) in trees and (i2 + dj, j2 - di) in trees:
        total += 1

print(total // 2)
