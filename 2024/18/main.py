# %% imports
import sys

sys.path.append("../..")
import json
import operator as op
import re
from collections import Counter, defaultdict
from copy import deepcopy
from functools import cmp_to_key, lru_cache, partial, reduce
from itertools import (accumulate, combinations, combinations_with_replacement,
                       permutations, zip_longest)
from pathlib import Path
from pprint import pprint

from more_itertools import (bucket, chunked, distinct_combinations,
                            distinct_permutations, distribute, locate, sliced,
                            split_at, split_into, split_when, windowed)

from algs import dijkstra, floyd_warshall
from graph_utils import iden_cross
from grid_utils import get_adjacent, get_from_grid, hgrow, vgrow, walk_from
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
    return list(map(int, line.split(",")))[::-1]


with timed():
    teststart = parse_all_lines(test_lines, parse_line)
    start = parse_all_lines(input_lines, parse_line)

# %% main
size = 71
grid = [["." for _ in range(size)] for _ in range(size)]

for i, j in start[:1024]:
    grid[i][j] = "#"

pprint(grid)


# %%
def make_graph(grid):
    G = {}
    for c, _ in get_from_grid(grid, lambda x: x == "."):
        G[c] = {}
        for c2, _ in get_adjacent(grid, c, diag=False, criteria=lambda x: x == "."):
            G[c][c2] = 1
    return G


G = make_graph(grid)
# %%
dist, prev = dijkstra(G, (0, 0))
print(dist[70, 70])

# %%
# %% PART 2
# %%

x = 3025

size = 71
grid = [["." for _ in range(size)] for _ in range(size)]

for i, j in start[:x]:
    grid[i][j] = "#"
print(grid)

for i, j in start[x:]:
    print(i, j)
    grid[i][j] = "#"

    G = make_graph(grid)
    _, prev = dijkstra(G, (0, 0))
    if prev[70, 70] is None:
        break
