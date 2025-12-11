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
    out = {root: nodes for root, nodes in [func(line) for line in lines]}
    return out


# %% parse input
def parse_line(line: str):
    root, b = line.split(": ")
    nodes = b.split()
    return root, nodes


with timed():
    teststart = parse_all_lines(test_lines, parse_line)
    start = parse_all_lines(input_lines, parse_line)

pprint(teststart)


# %% main
def dfs(curr: str, nodes: dict, goal: str):
    if curr == goal:
        return 1
    if curr in nodes:
        return sum(dfs(child, nodes, goal) for child in nodes[curr])
    return 0


def part1(st):
    return dfs("you", st, "out")


# %%
part1(start)


# %%
# %% PART 2
# %%
p = Path("test2.txt")
if p.exists():
    test_txt = p.read_text()
    test_lines = test_txt.splitlines()

teststart = parse_all_lines(test_lines, parse_line)
start = parse_all_lines(input_lines, parse_line)
# %%


def dfs2(curr: str, nodes: dict, visited: set, goal: str):
    if curr == goal:
        print(len(visited))
        if "fft" in visited and "dac" in visited:
            print("good")
            return 1
        return 0

    visited = visited.union([curr])
    if any(child in visited for child in nodes[curr]):
        raise AssertionError("LOOP")
    return sum(dfs2(child, nodes, visited, goal) for child in nodes[curr])


def part2(st):
    return dfs2("svr", st, set(), "out")


# %%
def get_reverse_nodes(nodes: dict):
    rev_nodes = defaultdict(lambda: [])
    for k, vs in nodes.items():
        for v in vs:
            rev_nodes[v].append(k)
    return dict(rev_nodes)


# %%
nodes = start
rev_nodes = get_reverse_nodes(start)

# %%
dfs("dac", rev_nodes, "svr")
