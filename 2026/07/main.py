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
test_txt = Path("test.txt").read_text()
test_lines = test_txt.splitlines()
print(f"read {len(test_lines)} test lines")
input_txt = Path("input.txt").read_text()
input_lines = input_txt.splitlines()
print(f"read {len(input_lines)} lines")


# %% parse input
def parse_input(input: list[str]):
    locations = {}
    for item in input:
        item = item.split()
        if "at" in item:
            a, b = item[-1].split(",")
            locations[item[0]] = {"type": "given", "coords": (int(a), int(b))}
        elif "between" in item:
            locations[item[0]] = {"type": "between", "item1": item[-3], "item2": item[-1]}
        elif "from" in item:
            a, b = item[2].split(",")
            locations[item[0]] = {"type": "rel", "coords": (int(a), int(b)), "item1": item[-1]}
        else:
            raise ValueError(item)
    return locations


TEST_INPUT = parse_input(test_lines)
MAIN_INPUT = parse_input(input_lines)

# %%
start = MAIN_INPUT
pprint(start)


# %%
def find_locations(locations: dict[str, dict]):
    known = {k: v["coords"] for k, v in start.items() if v["type"] == "given"}
    pending = {k for k in start if k not in known}
    while True:
        added = set()

        for p in pending:
            loc = locations[p]

            if loc["type"] == "rel" and (k := loc["item1"]) in known:
                i1, j1 = known[k]
                i2, j2 = loc["coords"]
                known[p] = i1 + i2, j1 + j2
                added.add(p)
            # type = 'between'
            elif (k1 := loc["item1"]) in known and (k2 := loc["item2"]) in known:
                i1, j1 = known[k1]
                i2, j2 = known[k2]
                known[p] = (i1 + i2) // 2, (j1 + j2) // 2
                added.add(p)
        pending.difference_update(added)

        if not added:
            print("No now locations found!")
            break

    print(len(pending))
    return known


# %%
known = find_locations(locations=start)
# pprint(known)
print(known["SHOVEL"])

# %%
# %% PART 2
# %%
mini = min(k[0] for k in known.values())
minj = min(k[1] for k in known.values())

maxi = max(k[0] for k in known.values())
maxj = max(k[1] for k in known.values())

print((mini, minj), (maxi, maxj))

# %%
known2 = {k: (i - mini, j - minj) for k, (i, j) in known.items()}
pprint(known2)

# %%
grid = []
h = maxi - mini + 1
w = maxj - minj + 1
for _ in range(h):
    grid.append([1] * w)

for i, j in known2.values():
    grid[i][j] = 0

# %%
with open("tmp.pbm", "w") as f:
    f.write(f"P1\n{w} {h}\n")
    f.write(s)
