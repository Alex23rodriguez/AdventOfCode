# %% imports
import sys
from typing import Callable, Generator, Iterator, Type

import numpy as np
from tqdm import tqdm

sys.path.append("../..")
import json
import operator as op
import re
from collections import Counter, defaultdict
from copy import deepcopy
from functools import cmp_to_key, lru_cache, partial, reduce
from itertools import (accumulate, combinations, combinations_with_replacement,
                       permutations, product, zip_longest)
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
input_txt = Path("input.txt").read_text()


# %%
def parse_input(input):
    *pieces, boards = input.split("\n\n")
    pieces = [p.split()[1:] for p in pieces]
    boards = boards.split("\n")[:-1]

    def parse_piece(piece):
        return np.array([tuple(map(lambda c: int(c == "#"), row)) for row in piece])

    def parse_board(board):
        size, *pieces = board.split()
        size = list(map(int, size[:-1].split("x")))
        pieces = list(map(int, pieces))
        return {"size": size, "num_pieces": pieces}

    pieces = list(map(parse_piece, pieces))
    boards = list(map(parse_board, boards))
    return pieces, boards


teststart = parse_input(test_txt)
start = parse_input(input_txt)


# %%
# types
Piece = np.ndarray
PieceSpec = list[Piece]

GridPiece = np.ndarray
GridSpec = list[GridPiece]
Coord = tuple[int, int]

# %%


def rot90(piece: Piece) -> Piece:
    t = piece.T
    return np.array([row[::-1] for row in t])


def manip_piece(piece: Piece, rot: int, flip=False) -> Piece:
    for _ in range(rot):
        piece = rot90(piece)
    if flip:
        piece = np.array([row[::-1] for row in piece])
    return piece


def get_piece_spec(piece: Piece) -> PieceSpec:
    spec_set = set()
    for r in range(4):
        p = manip_piece(piece, r, False)
        spec_set.add(tuple(tuple(row) for row in p))

        p = manip_piece(piece, r, True)
        spec_set.add(tuple(tuple(row) for row in p))
    return [np.array(v, dtype=int) for v in spec_set]


def get_piece_in_grid(grid_size: Coord, piece: Piece, pos: Coord) -> GridPiece:
    i0, j0 = pos
    piece_grid = np.zeros([grid_size[0], grid_size[1]], dtype=int)
    # print(grid_size)

    for i, row in enumerate(piece):
        for j, v in enumerate(row):
            piece_grid[i0 + i][j0 + j] = v
    return piece_grid


def get_all_grid_pieces_for_piece(grid_size: Coord, piece: Piece) -> GridSpec:
    a, b = grid_size

    grid_pieces = []
    for i in range(a - len(piece) + 1):
        for j in range(b - len(piece[0]) + 1):
            # print(i, j)
            grid_pieces.append(get_piece_in_grid(grid_size, piece, (i, j)))
    return grid_pieces


def extend_spec_to_grid(
    grid_size: Coord,
    spec: PieceSpec,
) -> GridSpec:
    ans = []
    for p in spec:
        ans.extend(get_all_grid_pieces_for_piece(grid_size, p))

    return ans


# %%
def draw_grid(grid: GridPiece):
    print()
    for row in grid:
        print("".join(row.astype(str)).replace("0", ".").replace("1", "#"))


# %%
def yield_samples_single_piece(grid_spec: GridSpec, num: int, grid_size: Coord) -> Generator[GridPiece, None, None]:
    for combination in combinations(grid_spec, num):
        base_grid = np.zeros(grid_size, dtype=int)
        for p in combination:
            base_grid += p
            if base_grid.max() == 2:
                break
        else:
            yield base_grid


# %%
def checks(base: GridPiece, generators: list[GridSpec]) -> bool:
    if not generators:
        print("FOUND")
        draw_grid(base)
        return True

    # print("generators left:")
    # print(len(generators))

    nxt, *others = generators

    for grid in nxt:
        new = base + grid
        # print("current base:")
        # draw_grid(base)
        # print("adding grid:")
        # draw_grid(grid)
        # print("result:")
        # draw_grid(new)
        # input()
        if new.max() == 1:
            # print("going deeper")
            ans = checks(new, others)
            if ans:
                return True

    return False


def check_board(grid_size: Coord, num_pieces: list[int], specs: list[PieceSpec]) -> bool:
    # get grid specs
    grid_specs = [extend_spec_to_grid(grid_size, spec) for spec in specs]
    # for grid_spec in grid_specs:
    #     print("SPEC")
    #     for grid in grid_spec:
    #         draw_grid(grid)

    for i, grid_spec in enumerate(grid_specs):
        print(f"piece {i} has a grid spec of size {len(grid_spec)}")

    generators: list[GridSpec] = []
    for grid_spec, num in zip(grid_specs, num_pieces):
        for _ in range(num):
            # print("added generator for:")
            # draw_grid(grid_spec[0])
            g = grid_spec.copy()
            generators.append(g)

    for grid in tqdm(generators[0], total=len(generators[0])):
        ans = checks(grid, generators[1:])
        if ans:
            return True

    return False
    return checks(np.zeros(grid_size, dtype=int), generators)


# %%
def part1(st):
    base_pieces, boards = st
    all_specs = [get_piece_spec(piece) for piece in base_pieces]
    for i, spec in enumerate(all_specs):
        print(f"piece {i} has {len(spec)} versions")

    ans = 0
    for board in tqdm(boards[1:]):
        print(f"checking board {board}")
        if check_board(board["size"][::-1], board["num_pieces"], all_specs):
            print("======================== Works! ========================")
            ans += 1
        else:
            print("======================== Doesn't work! ========================")

    return ans


part1(teststart)

# %%
st = teststart

# %%
base_pieces, boards = st
all_specs = [get_piece_spec(piece) for piece in base_pieces]
for i, spec in enumerate(all_specs):
    print(f"piece {i} has {len(spec)} versions")

# %%
piece = all_specs[2][1]
draw_grid(piece)

# %%
grid_size = (6, 6)
everything = [extend_spec_to_grid(grid_size, spec) for spec in all_specs]

# %%
len(everything)

# %%
for i, spec_in_grid in enumerate(everything):
    print(f"piece {i} has a grid spec of size {len(spec_in_grid)}")
    # for grid in spec_in_grid:
    # draw_grid(grid)
# %%
len(everything[2])

# %%
for g in yield_samples_single_piece(everything[2], 2, grid_size):
    draw_grid(g)
    input()


# %%
# %% PART 2
# %%

# %%
num_pieces = [0, 0, 2, 0, 1, 1]
generators = [
    yield_samples_single_piece(
        grid_spec,
        num,
        grid_size,
    )
    for grid_spec, num in zip(everything, num_pieces)
    if num > 0
]
print(len(generators))

# %%
for grids in product(*generators):
    base_grid = np.zeros(grid_size, dtype=int)
    for g in grids:
        base_grid += g
        if base_grid.max() == 2:
            print("bad")
            break
    else:
        assert False, "FOUND SOMETHING"

# %%
draw_grid(base_grid)
