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
                            distinct_permutations, distribute, locate, sliced,
                            split_at, split_into, split_when, windowed)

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
    return out


# %% util defenitions


# %% parse input
def parse_line(line: str):
    # TODO
    return line


with timed():
    teststart = parse_all_lines(test_lines, parse_line)
    start = parse_all_lines(input_lines, parse_line)

# %% main
teststart

# %%
num_keypad = [
    ["7", "8", "9"],
    ["4", "5", "6"],
    ["1", "2", "3"],
    ["_", "0", "A"],
]
dir_keypad = [
    ["_", "^", "A"],
    ["<", "v", ">"],
]


# %%
def move(pad, frm, to):
    i1, j1 = next(get_from_grid(pad, lambda x: x == frm))[0]
    i2, j2 = next(get_from_grid(pad, lambda x: x == to))[0]

    ans = ""
    if i1 < i2:
        ans += "v" * (i2 - i1)
    else:
        ans += "^" * (i1 - i2)

    if j1 < j2:
        ans += ">" * (j2 - j1)
    else:
        ans += "<" * (j1 - j2)
    return ans


# %%
def move(pad, frm, to):
    i1, j1 = next(get_from_grid(pad, lambda x: x == frm))[0]
    i2, j2 = next(get_from_grid(pad, lambda x: x == to))[0]

    ans = ""
    if j1 > j2:
        ans += "<" * (j1 - j2)

    if i1 < i2:
        ans += "v" * (i2 - i1)

    if j1 < j2:
        ans += ">" * (j2 - j1)

    if i1 > i2:
        ans += "^" * (i1 - i2)
    return ans


# %%


def dist(pad, frm, to):
    c1 = next(get_from_grid(pad, lambda x: x == frm))[0]
    c2 = next(get_from_grid(pad, lambda x: x == to))[0]

    return abs(c1[0] - c2[0]) + abs(c1[1] - c2[1])


# %%
def get_move(pad):
    move_dict = defaultdict(lambda: {})
    for row1 in pad:
        for row2 in pad:
            for button1 in row1:
                for button2 in row2:
                    move_dict[button1][button2] = move(pad, button1, button2)
    return move_dict


# %%
num_move = get_move(num_keypad)
dir_move = get_move(dir_keypad)

# %%
pprint(dir_move)
# %%


def calc_dist(code):
    r1 = "A".join(num_move[frm][to] for frm, to in zip("A" + code, code)) + "A"
    print(r1)
    r2 = "A".join(dir_move[frm][to] for frm, to in zip("A" + r1, r1)) + "A"
    print(r2)
    me = "A".join(dir_move[frm][to] for frm, to in zip("A" + r2, r2)) + "A"
    print(me)

    return code, r1, r2, me


# %%
dists = {code: len(calc_dist(code)[-1]) for code in teststart}
# %%
t = calc_dist(teststart[-1])
# %%
t[0]
# %%
dists
# %%
ans = [(int(k[:-1]), v) for k, v in dists.items()]
ans
# %%
# %% PART 2
# %%
p = Path("test2.txt")
if p.exists():
    test_txt = p.read_text()
    test_lines = test_txt.splitlines()


# %% util defenitions


# %%
# parse input - change parse_line if necessary
# change parse_line if necessary
def parse_line_2(line: str):
    # TODO
    return parse_line(line)


with timed():
    teststart = parse_all_lines(test_lines, parse_line_2)
    start = parse_all_lines(input_lines, parse_line_2)

# %% main
# sol v
# <v<A>>^AvA^A<vA<AA>>^AAvA<^A>AAvA^A<vA>^AA<A>A<v<A>A>^AAAvA<^A>A

# v<<A^>>AvA^Av<<A^>>AAv<A<A^>>AA<Av>AA^Av<A^>AA<A>Av<A<A^>>AAA<Av>A^A
# me  ^
