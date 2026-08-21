# %% imports
import pickle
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
def reduce_available(
    grid_specs: list[GridSpec],
    curr_piece_index: int,
    new_base: GridPiece,
    previous_available: list[list[int]],
):
    new_available_positions = []
    for i, prev_av in enumerate(previous_available):
        if i < curr_piece_index:
            new_available_positions.append([])
        else:
            new_available_positions.append([ind for ind in prev_av if not (grid_specs[i][ind] & new_base).any()])
    return new_available_positions


# %%


def checks(
    grid_specs: list[GridSpec],
    curr_piece_index: int,
    base: GridPiece,
    pieces_left: list[int],
    available_positions: list[list[int]],
):
    while pieces_left[curr_piece_index] == 0:
        curr_piece_index += 1
        if curr_piece_index == len(pieces_left):
            print("FOUND")
            draw_grid(base)
            return base

    nxt_pieces = list(pieces_left)
    nxt_pieces[curr_piece_index] -= 1

    for available in available_positions[curr_piece_index]:
        grid = grid_specs[curr_piece_index][available]

        overlap = base & grid
        # print("base")
        # draw_grid(base)
        # print("grid")
        # draw_grid(grid)
        # print("overlap")
        # draw_grid(overlap)
        # input()

        if not overlap.any():
            new = base | grid
            new_available_positions = reduce_available(grid_specs, curr_piece_index, new, available_positions)
            # if not any(new_available_positions):
            # print("skipping because no available")
            # continue
            # print("going deeper")
            # print("new available")
            # print(new_available_positions)

            ans = checks(
                grid_specs,
                curr_piece_index,
                new,
                nxt_pieces,
                new_available_positions,
            )
            if ans is not None:
                return ans


# %%


def check_board(grid_size: Coord, num_pieces: list[int], specs: list[PieceSpec]):
    # get grid specs
    grid_specs = [extend_spec_to_grid(grid_size, spec) for spec in specs]

    for i, grid_spec in enumerate(grid_specs):
        print(f"piece {i} has a grid spec of size {len(grid_spec)}")
        # for g in grid_spec:
        # draw_grid(g)

    available_positions = []
    for n, spec in zip(num_pieces, grid_specs):
        if n:
            available_positions.append(list(range(len(spec))))
        else:
            available_positions.append([])

    return checks(
        grid_specs,
        0,
        np.zeros(grid_size, dtype=bool),
        num_pieces,
        available_positions,
    )


import contextlib
# %%
import multiprocessing
import time
from contextlib import contextmanager


@contextmanager
def time_limit(minutes: float):
    timeout = minutes * 60

    def runner(fn, q):
        try:
            fn()
            q.put(None)
        except Exception as e:
            q.put(e)

    def run_block(block):
        q = multiprocessing.Queue()
        p = multiprocessing.Process(target=runner, args=(block, q))
        p.start()
        p.join(timeout)

        if p.is_alive():
            p.terminate()
            p.join()
            raise TimeoutError(f"Time limit of {minutes} minutes exceeded")

        result = q.get()
        if result:
            raise result

    yield lambda block: run_block(block)


# %%
def part1(st):
    base_pieces, boards = st
    all_specs = [get_piece_spec(piece) for piece in base_pieces]
    for i, spec in enumerate(all_specs):
        print(f"piece {i} has {len(spec)} versions")

    ans = []
    for board in tqdm(boards):
        print(f"checking board {board}")
        y, x = board["size"]

        try:
            with time_limit(1) as run:
                t = check_board((x, y), board["num_pieces"], all_specs)
                ans.append(t)
                if t is not None:
                    print("======================== Works! ========================")
                else:
                    print("======================== Doesn't work! ========================")
        except TimeoutError:
            print("Did not finish")
            ans.append("Did not finish")

        with open("output.p", "wb") as f:
            pickle.dump(ans, f)

    return ans


with timed():
    ans = part1(start)


# %%
with open("output.p", "rb") as f:
    ans2 = pickle.load(f)

for i, b in enumerate(ans2):
    print(i)
    if b is not None:
        draw_grid(b)

    elif isinstance(b, str):
        print("did not finish")

    else:
        print("not possible")
