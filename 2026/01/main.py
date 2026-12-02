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
from grid_utils import get_adjacent, get_from_grid, hgrow, vgrow, walk_from
from util import timed

# %% read files
test_txt = Path("test.txt").read_text()
test_lines = test_txt.splitlines()
print(f"read {len((test_lines))} test lines")
input_txt = Path("input.txt").read_text()
input_lines = input_txt.splitlines()
print(f"read {len((input_lines))} lines")


# %%
start = list(map(int, input_lines))
test_start = list(map(int, test_lines))

# %% main
reduce(op.mul, [a for a, _ in Counter(test_start).most_common(3)[:3]])
# %%

reduce(op.mul, [a for a, _ in Counter(start).most_common(3)[:3]])


# %%
# %% PART 2
# %%

reduce(op.mul, [a for a, _ in Counter(test_start).most_common()[-3:]])
# %%

reduce(op.mul, [a for a, _ in Counter(start).most_common()[-3:]])
