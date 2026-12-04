# %% imports
import sys

sys.path.append("../..")
from collections import Counter
from pathlib import Path

# %% read files
test_txt = Path("test.txt").read_text()
test_lines = test_txt.splitlines()
print(f"read {len(test_lines)} test lines")
input_txt = Path("input.txt").read_text()
input_lines = input_txt.splitlines()
print(f"read {len(input_lines)} lines")


# %% parse input
def parse_input(input: list[str]):
    return input[0]


TEST_INPUT = parse_input(test_lines)
MAIN_INPUT = parse_input(input_lines)

# %%
start = MAIN_INPUT
# start = "rybryb"
# start = "roygbvroygbvroygbv"
print(start)


# %% main
pattern = "roygbv"
n = len(pattern)

dpattern = pattern * 2


def get_distance(program):

    pos = 0
    total = 0
    for c in program:
        i = dpattern.find(c, pos + 1)
        total += i - pos
        pos = i % n
        # print(total)
    return total


print(get_distance(start))


# %%
# %% PART 2
# %%
count = Counter(start)

ans = "".join([c * count[c] for c in "rvbgyo"])
print(ans)

print(get_distance(ans))
