# %% imports
import sys

sys.path.append("../..")
import json
import operator as op
import re
from bisect import insort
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
    return line


with timed():
    teststart = parse_all_lines(test_lines, parse_line)
    start = parse_all_lines(input_lines, parse_line)

# %% main
grid = deepcopy(teststart)
# %%

pprint(grid)
i, r = next(get_from_grid(grid, lambda x: x == "S"))[0]
init_coord = complex(r, i)
i, r = next(get_from_grid(grid, lambda x: x == "E"))[0]
end_coord = complex(r, i)
# %%
not_walls = set((complex(r, i) for (i, r), _ in get_from_grid(grid, lambda x: x != "#")))

# note that north and south are inverted
dirs = [1 + 0j, 0 + 1j, -1 + 0j, 0 - 1j]
# %%
G = {}

for c1 in not_walls:
    r1, i1 = c1.real, c1.imag
    for c2 in dirs:
        r2, i2 = c2.real, c2.imag

        # add turining
        G[c1, c2] = {(c1, 1j * c2): 1000, (c1, -1j * c2): 1000}

        # add forward
        if c1 + c2 in not_walls:
            G[c1, c2][c1 + c2, c2] = 1

print(len(G))
# %%
east = 1 + 0j
init_node = (init_coord, east)
with timed():
    dist, prev = dijkstra(G, init_node, log=True)

# %%
pprint(dist)
# %%
print(min(dist[end_coord, d] for d in dirs))


# %%
# %% PART 2
# %%
def dijkstra_all_paths(G, s, log=False):
    dist = {}
    prev = {}
    queue = []
    remaining = set()
    for v in G:
        dist[v] = float("inf")
        prev[v] = []
        insort(queue, (-dist[v], v), key=lambda k: k[0])
        remaining.add(v)

    dist[s] = 0
    queue = [(d, v) for (d, v) in queue if v != s]
    queue.append((0, s))

    while queue:
        if log:
            print(f"{len(G) - len(queue)} / {len(G)} ({1 - (len(queue)/len(G)):.2%})")

        (_, u) = queue.pop()
        remaining.remove(u)

        for v in G[u]:
            if v not in remaining:
                continue
            alt = dist[u] + G[u][v]
            if alt < dist[v]:
                dist[v] = alt
                prev[v] = [u]

                # delete from queue, and add again in order
                queue = [(d2, v2) for (d2, v2) in queue if v2 != v]
                insort(queue, (-alt, v), key=lambda k: k[0])
            elif alt == dist[v]:
                dist[v] = alt
                prev[v].append(u)

                # delete from queue, and add again in order
                queue = [(d2, v2) for (d2, v2) in queue if v2 != v]
                insort(queue, (-alt, v), key=lambda k: k[0])
    return dist, prev


# %% util defenitions
with timed():
    dist, prev = dijkstra_all_paths(G, init_node)
# %%
print([(d, dist[end_coord, d]) for d in dirs])
# %%
# end_node = (end_coord, 1 + 0j)
end_node = (end_coord, -1j)
assert dist[end_node] == min(dist[end_coord, d] for d in dirs)
# %%


def backtrack(node, start, prev, visited):
    if node == start:
        return
    for p in prev[node]:
        if p not in visited:
            visited.add(p)
            backtrack(p, start, prev, visited)


# %%
visited = set([end_node])

backtrack(end_node, init_node, prev, visited)

visited_coords = set(v[0] for v in visited)
# %%
len(visited_coords)
