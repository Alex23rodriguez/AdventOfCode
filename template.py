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
n = 1
raw_tests = []
while (path := Path(f"test{n}.txt")).exists():
    raw_tests.append(path.read_text().splitlines())
    print(f"read {len(raw_tests[-1])} test lines")
    n += 1

raw_input = Path("input.txt").read_text().splitlines()
print(f"read {len(raw_input)} lines")


# %% parse input
def parse_input(input: list[str]):
    return input


TEST_INPUTS = [parse_input(lines) for lines in raw_tests]
MAIN_INPUT = parse_input(raw_input)

# %%
input = TEST_INPUTS[0]

# %%
print(input)

# %%
# %% PART 2
# %%
