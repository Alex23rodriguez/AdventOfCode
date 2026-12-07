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
            locations[item[0]] = {"type": "known", "coords": (int(a), int(b))}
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
    known = {k: v["coords"] for k, v in locations.items() if v["type"] == "known"}
    pending = {k for k in locations if k not in known}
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
            print("No new locations found!")
            break

    print("pending", len(pending))
    return known


# %%
with timed():
    known = find_locations(locations=start)
    # pprint(known)
    print("known", len(known))
    print(known["SHOVEL"])


# %%
# %% PART 2
# %%
def parse_input2(input: list[str]) -> tuple[dict[str, tuple[int, int]], dict[str, defaultdict[str, list]], set]:
    known = {}
    between = defaultdict(list)
    rel = defaultdict(list)
    double = defaultdict(list)
    keys = set()

    for item in input:
        item = item.split()
        if "at" in item:
            a, b = item[-1].split(",")
            known[item[0]] = (int(a), int(b))
            keys.add(item[0])

        elif "between" in item:
            # A is between B and C
            between[item[0]].append((item[-3], item[-1]))

            # B is double from C to A
            double[item[-3]].append((item[-1], item[0]))
            # C is double from B to A
            double[item[-1]].append((item[-3], item[0]))
            keys.update((item[0], item[-3], item[-1]))

        elif "from" in item:
            a, b = item[2].split(",")
            rel[item[0]].append((item[-1], (int(a), int(b))))
            rel[item[-1]].append((item[0], (-int(a), -int(b))))

            keys.update((item[0], item[-1]))
        else:
            raise ValueError(item)
    return known, {"between": between, "double": double, "rel": rel}, keys


# %%
TEST_INPUT = parse_input2(test_lines)
MAIN_INPUT = parse_input2(input_lines)

# %%
start = MAIN_INPUT

# %%
known, facts, keys = MAIN_INPUT


# %%
def find_locations2(known: dict[str, tuple[int, int]], facts: dict[str, defaultdict[str, list]], keys: set):
    known = {}

    pending = {k for k in keys if k not in known}
    while True:
        print("pending", len(pending))
        added = set()

        for p in pending:
            locs = locations[p]

            for loc in locs:
                if loc["type"] == "rel" and (k := loc["item1"]) in known:
                    i1, j1 = known[k]
                    i2, j2 = loc["coords"]
                    known[p] = i1 + i2, j1 + j2
                    added.add(p)
                    break
                # type = 'between'
                elif loc["type"] == "between" and (k1 := loc["item1"]) in known and (k2 := loc["item2"]) in known:
                    i1, j1 = known[k1]
                    i2, j2 = known[k2]
                    known[p] = (i1 + i2) // 2, (j1 + j2) // 2
                    added.add(p)
                    break
                # type = 'double'
                elif loc["type"] == "double" and (k1 := loc["item1"]) in known and (k2 := loc["item2"]) in known:
                    i1, j1 = known[k1]
                    i2, j2 = known[k2]
                    known[p] = i2 + (i2 - i1), j2 + (j2 - j1)
                    added.add(p)
                    break

        pending.difference_update(added)

        if not added:
            print("No new locations found!")
            break

    print(len(pending))
    return known


# %%
# relevant to x
seen = {"X"}
added = {"X"}

while added:
    new = set()
    for k in added:
        for fact in start[k]:
            if "item1" in fact:
                new.add(fact["item1"])
            if "item2" in fact:
                new.add(fact["item2"])
    new.difference_update(seen)
    seen.update(new)
    added = new

pprint({k for k in start if k not in seen})


# %%
pprint(keys)
pprint(facts)
exit()

# %%
print(len(start))
# start = {k: v for k, v in start.items() if k in seen}
# print(len(start))

# %%
with timed():
    known = find_locations2(locations=start)
    print("known", len(known))


# %%
# replace
def replace(start, known):
    for locs in start.values():
        for d in locs:
            if (k := d.get("item1")) in known:
                d["item1"] = known[k]
            if (k := d.get("item2")) in known:
                d["item2"] = known[k]

    pprint({k: v for k, v in start.items() if k not in known})


replace(start, known)
