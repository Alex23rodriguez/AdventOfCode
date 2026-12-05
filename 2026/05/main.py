# %% imports
import sys
from typing import Callable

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
    buttons = [b[1:-1] for b in input[0].split()]
    return buttons


TEST_INPUT = parse_input(test_lines)
MAIN_INPUT = parse_input(input_lines)

# %%
start = MAIN_INPUT
print(start)

# %%
#### PART 1
# %%


def button_to_op(btn: str) -> Callable[[int], int]:
    if btn == "bksp":
        return lambda x: int(str(x)[:-1]) if len(str(x)) > 1 else 0

    if btn == "oct":
        return lambda x: int(oct(x)[2:])

    # simple number
    if len(btn) == 1:
        return lambda x: int(str(x) + btn)

    if btn[0] == "/":
        return lambda x: x // int(btn[1])

    if btn[0] == "*":
        return lambda x: x * int(btn[1])

    # A -> B
    return lambda x: int(str(x).replace(btn[0], btn[-1]))


# %%
ops = [button_to_op(b) for b in start]

# %%


def wrapped_search(seen, val, depth, max_depth):
    if depth == max_depth:
        return

    for f in ops:
        v = f(val)
        seen.add(v)
        wrapped_search(seen, v, depth + 1, max_depth)


def search(max_depth):
    seen = {0}
    wrapped_search(seen, 0, 0, max_depth)
    return seen


# %%

seen = search(3)
print(sorted(seen))
print(sum(seen))

# %%
#### PART 2
# %%


def wrapped_search2(seen, val, new):
    for f in ops:
        v = f(val)
        if v not in seen and len(str(v)) <= 4:
            seen.add(v)
            new.add(v)


def search2():
    seen = set()
    new = {0}
    while new:
        val = new.pop()
        wrapped_search2(seen, val, new)

    return seen


# %%

seen = search2()
# print(sorted(seen))
print(sum(seen))
