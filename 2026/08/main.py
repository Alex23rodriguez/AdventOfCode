# %% imports
import sys

sys.path.append("../..")
from math import floor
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
    return (
        input[0].split()[-1],
        int(input[1].rsplit(maxsplit=1)[-1]),
        int(input[2].rsplit(maxsplit=1)[-1]),
    )


TEST_INPUT = parse_input(test_lines)
MAIN_INPUT = parse_input(input_lines)

# %%
start = MAIN_INPUT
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
first += 100_000_000_000_000


# %%
# 0 -> 5
# 1 -> 6
# 2 -> 8
# 3 -> 11
# ...
# m = n*(n+1)/2 + 5
# <=> n = -1/2 + sqrt(2*m - 1/4 + 2*5)
def get_letter_at_pos(seed: str, m: int):
    while m >= len(seed):
        n = floor(-1 / 2 + (2 * m + 1 / 4 - 2 * len(seed)) ** 0.5)

        m1 = (n + 1) * (n + 2) // 2 + len(seed) - 1
        diff = m1 - m

        m = n + diff
        # print(m)
    return seed[m]


print(seed)

print("".join([get_letter_at_pos(seed, i) for i in range(first - 1, first - 1 + length)]))
