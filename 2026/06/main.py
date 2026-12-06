# %% imports
import sys

sys.path.append("../..")
from collections import defaultdict
from pathlib import Path

from grid_utils import get_from_grid, print_grid, rotate_clockwise, transpose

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
start = MAIN_INPUT
print(start)


# %%
def build_conn_dict(start):
    d = defaultdict(set)

    for c in start:
        a, b = c.split("-")
        a, b = int(a), list(map(int, b.split(",")))
        d[a].update(b)
        for e in b:
            d[e].add(a)

    return d


def is_corner(conns, x):
    return len(conns[x]) == 2


def is_edge(conns, x):
    return len(conns[x]) == 3


def next_row(prev_row: list[int], conns: dict[int, set[int]], used: set):
    # get leftmost
    for x in conns[prev_row[0]]:
        if x not in used:
            print(x)
            used.add(x)
            prev = x
            break

    assert prev  # type: ignore

    row = [prev]

    for x in prev_row[1:]:
        common = conns[prev].intersection(conns[x])

        for c in common:
            if c not in used:
                row.append(c)
                used.add(c)
                prev = c
                break

    return row


def build_grid(conns):
    # build top row
    corners = [c for c in conns if is_corner(conns, c)]
    top_left = corners[0]

    row = [top_left, next(iter(conns[top_left]))]
    used = set(row)

    while not is_corner(conns, row[-1]):
        for x in conns[row[-1]]:
            if x not in used and (is_corner(conns, x) or is_edge(conns, x)):
                row.append(x)
                used.add(x)

    grid = [row]
    # build other rows
    while True:
        grid.append(next_row(grid[-1], conns, used))
        if is_corner(conns, grid[-1][0]):
            break

    return grid


# %%
conns = build_conn_dict(start)
print(conns)

# %%
grid = build_grid(conns)
print_grid(grid, padding=2)

# %%
n = len(grid) // 2
print(grid[n][n])

# %%
# %% PART 2
# %%
coords = {b: a for a, b in get_from_grid(grid, lambda x: x <= 3)}

# %%
print(coords)
# %%
goal = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

# look for dist to goal all the same
params = None
for q in range(4):
    for tr in [False, True]:
        tmp = rotate_clockwise(grid, q)
        if tr:
            tmp = transpose(tmp)

        coords = {b: a for a, b in get_from_grid(tmp, lambda x: x <= 3)}

        dist_to_goal = set()
        for k, (i1, j1) in goal.items():
            i2, j2 = coords[k]
            di, dj = i1 - i2, j1 - j2

            dist_to_goal.add((di, dj))

        if len(dist_to_goal) == 1:
            print(f"{q=}, {tr=}")
            params = (q, tr, di, dj)
            break
    if params:
        break

# %%
q, tr, di, dj = params
print(f"{di=}, {dj=}")

correct = rotate_clockwise(grid, q)
if tr:
    correct = transpose(correct)

(i, j), _ = next(get_from_grid(correct, lambda x: x == 2026))

print(i, j)

coords = {b: a for a, b in get_from_grid(correct, lambda x: x <= 3)}
print(coords)

print(i + di, j + dj)
