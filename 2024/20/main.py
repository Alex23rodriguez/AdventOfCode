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
    # TODO
    return list(line)


with timed():
    teststart = parse_all_lines(test_lines, parse_line)
    start = parse_all_lines(input_lines, parse_line)

# %% main
grid = deepcopy(start)
start_coord = next(get_from_grid(grid, lambda x: x == "S"))[0]
end_coord = next(get_from_grid(grid, lambda x: x == "E"))[0]
# %%
start_coord
end_coord


# %%
def make_graph(grid):
    G = {}
    for c, _ in get_from_grid(grid, lambda x: x != "#"):
        G[c] = {}
        for c2, _ in get_adjacent(grid, c, diag=False, criteria=lambda x: x != "#"):
            G[c][c2] = 1
    return G


G = make_graph(grid)

# %%
dist, prev = dijkstra(G, start_coord, end=end_coord)

orig_time = dist[end_coord]
orig_time
# %%
c, _ = next(get_from_grid(grid, lambda x: x == "#"))
# %%
list(walk_from(grid, c, (0, 1), limit=1))


# %%
def get_candidate_cheats(grid):
    for c, _ in get_from_grid(grid, lambda x: x == "#"):
        left = list(walk_from(grid, c, (0, -1), limit=1))
        right = list(walk_from(grid, c, (0, 1), limit=1))
        if not left or not right:
            continue
        if left[0][1] == right[0][1] == ".":
            yield c
            continue

        up = list(walk_from(grid, c, (-1, 0), limit=1))
        down = list(walk_from(grid, c, (1, 0), limit=1))
        if not up or not down:
            continue
        if up[0][1] == down[0][1] == ".":
            yield c


# %%
# %%
ans = {}
candidate_cheats = list(get_candidate_cheats(grid))

for i, c in enumerate(candidate_cheats):
    print(f"{i} / {len(candidate_cheats)}")
    g = deepcopy(grid)
    g[c[0]][c[1]] = "."

    dist, prev = dijkstra(make_graph(g), start_coord)

    print(c, orig_time - dist[end_coord])
    if orig_time > dist[end_coord]:
        ans[c] = orig_time - dist[end_coord]
# %%
pprint(Counter(ans.values()))


# %%
# %% PART 2
# %%
p = Path("test2.txt")
if p.exists():
    test_txt = p.read_text()
    test_lines = test_txt.splitlines()


# %% util defenitions


# %%
# parse input - change parse_line if necessary
# change parse_line if necessary
def parse_line_2(line: str):
    # TODO
    return parse_line(line)


with timed():
    teststart = parse_all_lines(test_lines, parse_line_2)
    start = parse_all_lines(input_lines, parse_line_2)

# %% main
