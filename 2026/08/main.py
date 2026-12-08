# %% imports
import sys

sys.path.append("../..")
import json
import operator as op
import re
from collections import Counter, defaultdict, deque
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
    return (
        input[0].split()[-1],
        int(input[1].rsplit(maxsplit=1)[-1]),
        int(input[2].rsplit(maxsplit=1)[-1]),
    )


TEST_INPUT = parse_input(test_lines)
MAIN_INPUT = parse_input(input_lines)

# %%
start = TEST_INPUT
print(start)

# %%
seed, first, length = start


# %%
def find_password(seed, first, length):
    n = 1
    while len(seed) < first + length:
        seed += "".join(reversed(seed[n - 1 : 2 * n - 1]))
        n += 1
        print(seed)
        print(len(seed))
    return seed, seed[first - 1 : first - 1 + length]


# %%
final, ans = find_password(seed, first, length)
print(ans)

# %%
# %% PART 2
# %%
pos = defaultdict(list)
for i, c in enumerate(seed):
    pos[c].append(i)
pprint(pos)
print(pos["a"])

# %%
# diff = defaultdict(list)
# for k, v in pos.items():
#     for x, y in windowed(v, 2):
#         diff[k].append(y - x)
# pprint(diff)

# %%
first += 100_000_000_000_000

# %%
# print(find_password(seed, first, length))


# %%
# follow first letter
def follow_letter(init_pos, length, max_length):
    order = 10
    pos = deque([init_pos])
    window = [0, 1]
    while pos[-1] < max_length:
        if pos[-1] > order:
            order *= 10
            print(f"{pos[-1]:_}")
        while pos[0] < window[0]:
            pos.popleft()

        extend = []
        for p in pos:
            if p < window[1]:
                extend.append((window[1] - p - 1) + length)
            else:
                break
        pos.extend(sorted(extend))

        window[0] += 1
        window[1] = window[0] * 2 + 1

        length += window[0]

    return pos


# %%
with timed():
    print(seed, f"{first:_}", length)
    pos = follow_letter(0, len(seed), first + length)
