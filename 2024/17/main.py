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
def parse_all_lines(lines: list[str]):
    reg = {
        "A": int(lines[0].split()[-1]),
        "B": int(lines[1].split()[-1]),
        "C": int(lines[2].split()[-1]),
        "prog": list(map(int, lines[4].split()[-1].split(","))),
        "ip": 0,
        "out": [],
    }

    return reg


with timed():
    teststart = parse_all_lines(test_lines)
    start = parse_all_lines(input_lines)

# %% main
teststart


# %%
def lit(reg, op):
    return op


def combo(reg, op):
    if op <= 3:
        return op
    if op == 4:
        return reg["A"]
    if op == 5:
        return reg["B"]
    if op == 6:
        return reg["C"]

    assert False, f"Combo operand of {op} not valid"


# %%
def adv(reg, op):
    reg["A"] = int(reg["A"] / (2 ** combo(reg, op)))
    reg["ip"] += 2


def bxl(reg, op):
    reg["B"] = reg["B"] ^ lit(reg, op)
    reg["ip"] += 2


def bst(reg, op):
    reg["B"] = combo(reg, op) % 8
    reg["ip"] += 2


def jzn(reg, op):
    if reg["A"] == 0:
        reg["ip"] += 2
        return
    reg["ip"] = lit(reg, op)


def bxc(reg, op):
    reg["B"] = reg["B"] ^ reg["C"]
    reg["ip"] += 2


def out(reg, op):
    reg["out"].append(combo(reg, op) % 8)
    reg["ip"] += 2


def bdv(reg, op):
    reg["B"] = int(reg["A"] / (2 ** combo(reg, op)))
    reg["ip"] += 2


def cdv(reg, op):
    reg["C"] = int(reg["A"] / (2 ** combo(reg, op)))
    reg["ip"] += 2


funcs = {
    0: adv,
    1: bxl,
    2: bst,
    3: jzn,
    4: bxc,
    5: out,
    6: bdv,
    7: cdv,
}

# %%
reg = deepcopy(start)

# print(reg["prog"])
while reg["ip"] < len(reg["prog"]):
    prog = reg["prog"]
    p, o = prog[reg["ip"]], prog[reg["ip"] + 1]
    # print(f"{p = }, {o = }")
    # print(reg)
    funcs[p](reg, o)
print(reg["out"])

# %%
reg


# %%
# %% PART 2
# %%
def parse_all_lines(lines: list[str]):
    reg = {
        "A": int(lines[0].split()[-1]),
        "B": int(lines[1].split()[-1]),
        "C": int(lines[2].split()[-1]),
        "prog": list(map(int, lines[3].split()[-1].split(","))),
        "ip": 0,
        "out": [],
    }

    return reg


test_txt2 = """Register A: 2024
Register B: 0
Register C: 0
Program: 0,3,5,4,3,0"""
teststart = parse_all_lines(test_txt2.splitlines())
# %%


def test_a(A):
    reg = deepcopy(start)

    # A = 0b100_000
    reg["A"] = A

    while reg["ip"] < len(reg["prog"]):
        prog = reg["prog"]
        p, o = prog[reg["ip"]], prog[reg["ip"] + 1]
        # print(f"{p = }, {o = }")
        # print(reg)
        funcs[p](reg, o)

    print(reg["prog"])
    print(reg["out"])
    return reg


# %%


def out(reg, op):
    reg["out"].append(combo(reg, op) % 8)
    reg["ip"] += 2
    assert all(a == b for a, b in zip(reg["out"], reg["prog"]))


funcs = {
    0: adv,
    1: bxl,
    2: bst,
    3: jzn,
    4: bxc,
    5: out,
    6: bdv,
    7: cdv,
}


# %%
"""
Steps:

- 2, 4 - write A % 8 into B
- 1, 5 - write B XOR 5 into B
- 7, 5 - write A // (2 ^ B) into C
- 1, 6 - write B XOR 6 into B
- 4, _ - write B XOR C into B
- 5, 5 - out B % 8
- 0, 3 - write A // 8 into A
- 3, 0 - jump to beginning if A is not 0

out: (((A%8) XOR 3) XOR (A // (2 ^ ((A%8) XOR 5)))) % 8
next iter: A >> 3
"""


def calc_out(A):
    return (((A % 8) ^ 3) ^ (A // (2 ** ((A % 8) ^ 5)))) % 8, A // 8


# %%
first = {i: calc_out(i) for i in range(2**10)}

# %%
pprint([(a, bin(v[0]), bin(v[1])) for a, v in f127.items() if v[0] == 2])
# %%
pprint([(a, bin(v[0]), bin(v[1])) for a, v in f127.items() if v[0] == 4])
# %%
pprint([(a, bin(v[0]), bin(v[1])) for a, v in f127.items() if v[0] == 1])
# %%
pprint([(a, bin(v[0]), bin(v[1])) for a, v in f127.items() if v[0] == 5])


# %%

# %%
bout = {f"{a:012_b}": v[0] for a, v in first.items()}
# %%

G = {}
for a, o in bout.items():
    if o not in G:
        G[o] = []
    # G[o].append((a[3:], a[:3]))
    G[o].append(a)
# %%
pprint(G)
# %%
for k, v in G.items():
    print(k, len(v))
# %%
# _ ___ _0_ _3_ _3_ _0_ _5_ _5_ _3_ _4_ _6_ _1_ _5_ _7_ _5_ _1_ _4_ _2_

# 0 000 011

# 0 000 011 000
# 0 000 011 001
# 0 000 011 101
# 0 000 011 111

# 0 000 011 000 011
# 0 000 011 000 101
# 0 000 011 001 011
# 0 000 011 001 101
# 0 000 011 101 011
# 0 000 011 101 101
# 0 000 011 111 011
# 0 000 011 111 101
# 0 000 011 111 111
# %%
G2 = {}
for k, l in G.items():
    t = {}
    for v in l:
        if v[-3:] not in t:
            t[v[-3:]] = []
        t[v[-3:]].append(v)
    G2[k] = t
pprint(G2)
# %%
pprint([x for x in G[3] if x.startswith("00_0001_1")])
# %%
poss = ["00_1100_0", "00_1100_1", "00_1110_1", "00_1111_1"]
pprint([x for x in G[3] if any(x.startswith(p) for p in poss)])
# %%
poss = [
    "10_0001_1",
    "10_0010_1",
    "10_0101_1",
    "10_0110_1",
    "11_0101_1",
    "11_0110_1",
    "11_1101_1",
    "11_1110_1",
    "11_1111_1",
]
pprint([x for x in G[0] if any(x.startswith(p) for p in poss)])
# %%
bout = {f"{a:010b}": v[0] for a, v in first.items()}
# %%
G = {}
for a, o in bout.items():
    if o not in G:
        G[o] = []
    # G[o].append((a[3:], a[:3]))
    G[o].append(a)

# %%
pprint(G)
# %%
G2 = {}
for k1, l1 in G.items():
    G2[k1] = {}
    for v1 in l1:
        for k2, l2 in G.items():
            if k2 not in G2[k1]:
                G2[k1][k2] = []

            for v2 in l2:
                if v1[3:] == v2[:-3]:
                    G2[k1][k2].append((v1, v2))
# %%
l0 = "0000000011"


# %%
def pair(G2, k1, k2, prev):
    ans = []
    for p in prev:
        for v in G2[k1][k2]:
            if v[0] == p[-10:]:
                ans.append(f"{p}{v[1][-3:]}")
    return ans


# %%
pprint(pair(G2, 0, 3, [l0]))
# %%
rprog = prog[::-1]
layers = [[l0]]
for k1, k2 in zip(rprog, rprog[1:]):
    layers.append(pair(G2, k1, k2, layers[-1]))
# %%
for x in set(layers[-1]):
    print(x)
    _ = test_a(int(x, 2))

# %%
answers = sorted([int(x, 2) for x in layers[-1]])
# %%
f"{answers[0]:,}"
