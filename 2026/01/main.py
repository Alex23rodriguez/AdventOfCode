# %% imports
import sys

sys.path.append("../..")
import operator as op
from collections import Counter
from functools import reduce
from pathlib import Path

# %% read files
test_txt = Path("test.txt").read_text()
test_lines = test_txt.splitlines()
print(f"read {len(test_lines)} test lines")
input_txt = Path("input.txt").read_text()
input_lines = input_txt.splitlines()
print(f"read {len(input_lines)} lines")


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
