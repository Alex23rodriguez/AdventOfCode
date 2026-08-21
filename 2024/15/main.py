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
def parse_all_lines(txt: str):
    grid, dirs = txt.split("\n\n")

    grid = [list(g) for g in grid.splitlines()]
    dirs = dirs.replace("\n", "")
    return grid, dirs


with timed():
    teststart = parse_all_lines(test_txt)
    start = parse_all_lines(input_txt)


# %% main
def push(grid, obstacles):
    if obstacles[-1][1] == "#":
        # can't push aginst wall, so we move nothing
        return grid, obstacles[0][0]

    assert obstacles[-1][1] == "."
    for o1, o2 in windowed(obstacles, 2):
        if not o2 or not o1:
            break
        (i, j), _ = o2
        grid[i][j] = o1[1]

    (i, j), _ = obstacles[0]
    grid[i][j] = "."

    return grid, obstacles[1][0]


def move_dir(grid, robot, dir):
    d = [(0, 1), (1, 0), (0, -1), (-1, 0)][">v<^".index(dir)]

    obstacles = list(walk_from(grid, robot, d, start=True, end=True, criteria=lambda x: x == "O"))
    print(obstacles)
    return push(grid, obstacles)


def cost(grid):
    return sum(100 * i + j for (i, j), _ in get_from_grid(grid, criteria=lambda x: x == "O"))


# %%
pprint(teststart[0])
print(teststart[1])
# %%
grid, dirs = deepcopy(teststart)

robot = list(get_from_grid(grid, lambda x: x == "@"))[0][0]

# %%
for dir in dirs:
    grid, robot = move_dir(grid, robot, dir)

pprint(grid)
print(robot)
# %%
cost(grid)


# %%
# %% PART 2
# %%
def new_grid(grid):
    ng = []
    for g in grid:
        ng.append(
            list(
                "".join(g).replace("#", "##").replace("O", "[]").replace(".", "..").replace("@", "@."),
            )
        )
    return ng


def pprint(grid):
    for g in grid:
        print("".join(g))


def move_dir2(grid, robot, dir):
    d = [(0, 1), (1, 0), (0, -1), (-1, 0)][">v<^".index(dir)]

    obstacles = list(walk_from(grid, robot, d, start=True, end=True, criteria=lambda x: x in "[]"))

    if dir in "<>":
        # lateral movement is the same
        return push(grid, obstacles)

    # print(obstacles)
    return move_up_down(grid, obstacles, d)


def move_up_down(grid, obstacles, d):
    if obstacles[-1][1] == "#":
        # can't push aginst wall, so we move nothing
        return grid, obstacles[0][0]

    to_push = {obstacles[0][0]: obstacles[0][1]}
    pending = set([obstacles[1][0]])
    while pending:
        c = pending.pop()
        i, j = c

        ob = grid[i][j]

        if ob == "#":
            # don't make any changes
            return grid, obstacles[0][0]

        elif ob == "[":
            to_push[c] = ob
            if (i, j + 1) not in to_push:
                pending.add((i, j + 1))
            if (i + d[0], j) not in to_push:
                pending.add((i + d[0], j))

        elif ob == "]":
            to_push[c] = ob
            if (i, j - 1) not in to_push:
                pending.add((i, j - 1))
            if (i + d[0], j) not in to_push:
                pending.add((i + d[0], j))

    for (i, j), ob in to_push.items():
        grid[i][j] = '.'

    for (i, j), ob in to_push.items():
        grid[i + d[0]][j] = ob

    i, j = obstacles[0][0]

    return grid, (i + d[0], j)


def cost2(grid):
    return sum(100 * i + j for (i, j), _ in get_from_grid(grid, criteria=lambda x: x == "["))
# %%
grid, dirs = deepcopy(start)
grid = new_grid(grid)

robot = list(get_from_grid(grid, lambda x: x == "@"))[0][0]

pprint(grid)
# %%
for dir in dirs:
    grid, robot = move_dir2(grid, robot, dir)

pprint(grid)
print(robot)

# %%
cost2(grid)
