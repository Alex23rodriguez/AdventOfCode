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
                            distinct_permutations, distribute, locate,
                            partitions, sliced, split_at, split_into,
                            split_when, windowed)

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
    flags = [f.strip() for f in out[0].split(",")]
    return flags, out[2:]


# %% util defenitions


# %% parse input
def parse_line(line: str):
    # TODO
    return line


with timed():
    teststart = parse_all_lines(test_lines, parse_line)
    start = parse_all_lines(input_lines, parse_line)


# %% main
def is_possible(design: str, flags: list[str], hist=[], ans=[]):
    if not design:
        ans.append(hist)
        return
    for f in flags:
        if design.startswith(f):
            is_possible(design[len(f) :], flags, hist + [f], ans)


def wrapper(design: str, flags: list[str]):
    ans = []
    flgs = [f for f in flags if f in design]
    print(f"{len(flgs)} / {len(flags)}")
    is_possible(design, flgs, [], ans)
    return ans


# %%
flags, designs = start

# %%
composite_flags = set()
for f1 in flags:
    for f2 in flags:
        if f1 + f2 in flags:
            composite_flags.add(f1 + f2)

len(composite_flags)
# %%
unique_flags = set(flags) - composite_flags
len(unique_flags)
print(unique_flags)
# %%

result = {}
for d in designs:
    print(d)
    result[d] = wrapper(d, unique_flags)
    print(len(result[d]))

# %%
sum((len(v) > 0) for v in result.values())


# pprint(result)
# %%
# %% PART 2
# %%
def count_ways(design: str, flags: list[str], counts: dict[str, int]):
    if not design:
        return 1

    if design in counts:
        return counts[design]

    ans = 0
    for f in flags:
        if design.startswith(f):
            ans += count_ways(design[len(f) :], flags, counts)

    counts[design] = ans
    return ans


def wrapper(design: str, flags: list[str]):
    counts = {}
    ans = []
    flgs = [f for f in flags if f in design]
    print(f"{len(flgs)} / {len(flags)}")
    ans = count_ways(design, flgs, counts)
    return ans


# %%
flags, designs = start
# %%
result = {}
for d in designs:
    print(d)
    result[d] = wrapper(d, flags)
# %%
sum(result.values())
