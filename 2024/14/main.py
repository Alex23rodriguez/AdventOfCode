# %% imports
import sys

sys.path.append("../..")
import json
import operator as op
import re
from collections import Counter, defaultdict
from functools import cmp_to_key, lru_cache, partial, reduce
from itertools import (accumulate, combinations, combinations_with_replacement,
                       permutations, zip_longest)
from pathlib import Path
from pprint import pprint
from time import sleep

from more_itertools import (bucket, chunked, distinct_combinations,
                            distinct_permutations, distribute, flatten, locate,
                            sliced, split_at, split_into, split_when, windowed)

from algs import dijkstra, floyd_warshall
from graph_utils import iden_cross
from grid_utils import get_adjacent, get_from_grid, hgrow, vgrow
from util import timed

# %% read files
test_txt = Path("test.txt").read_text()
test_lines = test_txt.splitlines()
print(f"read {len((test_lines))} test lines")
input_txt = Path("input.txt").read_text()
input_lines = input_txt.splitlines()
print(f"read {len((input_lines))} lines")


# %% read functions
def parse_all_lines(lines: list[str], func):
    out = [func(line) for line in lines]
    return out


# %% util defenitions


# %% parse input
def parse_line(line: str):
    p, v = line.split()
    return {
        "p": tuple(map(int, p[2:].split(",")))[::-1],
        "v": tuple(map(int, v[2:].split(",")))[::-1],
    }


with timed():
    teststart = parse_all_lines(test_lines, parse_line)
    start = parse_all_lines(input_lines, parse_line)


# %% main
def step(positions):
    new_pos = []
    for d in positions:
        p = d["p"]
        v = d["v"]

        new_pos.append(
            {
                "p": (
                    (p[0] + v[0]) % grid_h,
                    (p[1] + v[1]) % grid_w,
                ),
                "v": v,
            }
        )
    return new_pos


def draw(positions):
    grid = [[0] * grid_w for _ in range(grid_h)]

    for d in positions:
        pi, pj = d["p"]
        grid[pi][pj] += 1

    for row in grid:
        print("".join([str(x) if x != 0 else "." for x in row]))
    print("\n\n")


# %%

positions = start

grid_w = 101
grid_h = 103

for _ in range(100):
    positions = step(positions)

draw(positions)
# %%
pprint([d["p"] for d in positions])

# %%
quadrants = [[0, 0], [0, 0]]
mi = grid_h // 2 + 1
mj = grid_w // 2 + 1

for d in positions:
    pi, pj = d["p"]
    if pi == mi - 1 or pj == mj - 1:
        continue

    quadrants[pi // mi][pj // mj] += 1

pprint(quadrants)
# %%
reduce(op.mul, flatten(quadrants))
# %%
# %% PART 2
# %%
# if you print a bunch, you'll notice that it looks suspicious on these numbers:
[51, 86, 154, 187]
# upon further inspection, you'll notice they are 103 and 101 apart (the width and height)
# %%
positions = start

grid_w = 101
grid_h = 103

i = 0
while True:
    if (i % 103) == 51 or (i % 101) == 86:
        print(i)
        draw(positions)
        sleep(0.3)

    positions = step(positions)
    i += 1
# %%
# stop it at 7055
