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
        return np.array([tuple(map(lambda c: c == "#", row)) for row in piece])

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
    return [np.array(v, dtype=bool) for v in spec_set]


def get_piece_in_grid(grid_size: Coord, piece: Piece, pos: Coord) -> GridPiece:
    i0, j0 = pos
    piece_grid = np.zeros([grid_size[0], grid_size[1]], dtype=bool)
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
        print("".join(row.astype(str)).replace("False", ".").replace("True", "#"))


# %%
# def yield_samples_single_piece(grid_spec: GridSpec, num: int, grid_size: Coord) -> Generator[GridPiece, None, None]:
#     for combination in combinations(grid_spec, num):
#         base_grid = np.zeros(grid_size, dtype=bool)
#         for p in combination:
#             base_grid += p
#             if base_grid.max() == 2:
#                 break
#         else:
#             yield base_grid


# %%
def checks(base: GridPiece, all_grids: list[GridSpec]) -> bool:
    if not all_grids:
        print("FOUND")
        draw_grid(base)
        return True

    # print("generators left:")
    # print(len(all_grids))

    nxt, *others = all_grids

    for grid in nxt:
        overlap = base & grid
        # print("current base:")
        # draw_grid(base)
        # print("adding grid:")
        # draw_grid(grid)
        # print("overlap:")
        # draw_grid(overlap)
        # input()

        if not overlap.any():
            # print("going deeper")
            ans = checks(base | grid, others)
            if ans:
                return True

    return False


def check_board(grid_size: Coord, num_pieces: list[int], specs: list[PieceSpec]) -> bool:
    # get grid specs
    grid_specs = [extend_spec_to_grid(grid_size, spec) for spec in specs]

    for i, grid_spec in enumerate(grid_specs):
        print(f"piece {i} has a grid spec of size {len(grid_spec)}")
        # for g in grid_spec:
        # draw_grid(g)

    all_grids: list[GridSpec] = []
    for grid_spec, num in zip(grid_specs, num_pieces):
        for _ in range(num):
            # print("added generator for:")
            # draw_grid(grid_spec[0])
            g = grid_spec.copy()
            all_grids.append(g)

    # for grid in tqdm(generators[0], total=len(generators[0])):
    #     ans = checks(grid, generators[1:])
    #     if ans:
    #         return True
    #
    # return False
    return checks(np.zeros(grid_size, dtype=bool), all_grids)


# %%
def part1(st):
    base_pieces, boards = st
    all_specs = [get_piece_spec(piece) for piece in base_pieces]
    for i, spec in enumerate(all_specs):
        print(f"piece {i} has {len(spec)} versions")

    ans = 0
    for board in tqdm(boards):
        print(f"checking board {board}")
        y, x = board["size"]
        if check_board((x, y), board["num_pieces"], all_specs):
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
for p in all_specs[0]:
    draw_grid(p)
# %%
boards

# %%

# ans = 0
# for board in tqdm(boards):
#     print(f"checking board {board}")
#     y, x = board["size"]
#     if check_board((x, y), board["num_pieces"], all_specs):
#         print("======================== Works! ========================")
#         ans += 1
#     else:
#         print("======================== Doesn't work! ========================")

# %%
board = boards[0]

y, x = board["size"]
if check_board((x, y), board["num_pieces"], all_specs):
    print("======================== Works! ========================")
else:
    print("======================== Doesn't work! ========================")
