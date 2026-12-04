# %% imports
import sys

sys.path.append("../..")
from pathlib import Path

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
    return input


TEST_INPUT = parse_input(test_lines)
MAIN_INPUT = parse_input(input_lines)

# %%
start = TEST_INPUT
print(start)


# %%
def calc_instruction_cost(instr: str):
    iloc = {}
    for i, c in enumerate(instr):
        if c != "?":
            iloc[i] = c

    n = 1
    while True:
        tmp = {}

        for k, v in iloc.items():
            x = k % n
            if x not in tmp:
                tmp[x] = v
            elif tmp[x] != v:
                break
        else:
            return n
        n += 1


# %%
with timed():
    total = []
    for instr in start:
        cost = calc_instruction_cost(instr)
        # print(cost)
        total.append(cost)
    print("total:", sum(total))

# %%
# %% PART 2
# %%
TEST2 = """rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r""".splitlines()

start = MAIN_INPUT
print(start)

# %%
instr = "".join(start)

print("cost:", calc_instruction_cost(instr))
