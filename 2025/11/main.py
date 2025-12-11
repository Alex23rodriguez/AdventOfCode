# %% imports
import sys

sys.path.append("../..")
from collections import defaultdict
from pathlib import Path
from pprint import pprint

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
def get_reverse_nodes(nodes: dict):
    rev_nodes = defaultdict(lambda: [])
    for k, vs in nodes.items():
        for v in vs:
            rev_nodes[v].append(k)
    return dict(rev_nodes)


# %%
def calculate_num_paths(start, children, goal):
    num_paths = {start: 1}
    parents = get_reverse_nodes(children)

    def _calculate_num_paths(node):
        ans = 0
        if node in parents:
            for parent in parents[node]:
                if parent not in num_paths:
                    _calculate_num_paths(parent)

                ans += num_paths[parent]
        num_paths[node] = ans

    _calculate_num_paths(goal)

    return num_paths[goal]


def part2(st):
    svr_fft = calculate_num_paths("svr", st, "fft")
    svr_dac = calculate_num_paths("svr", st, "dac")
    fft_dac = calculate_num_paths("fft", st, "dac")
    dac_fft = calculate_num_paths("dac", st, "fft")
    fft_out = calculate_num_paths("fft", st, "out")
    dac_out = calculate_num_paths("dac", st, "out")

    print(f"{svr_fft = }")
    print(f"{svr_dac = }")
    print(f"{fft_dac = }")
    print(f"{dac_fft = }")
    print(f"{fft_out = }")
    print(f"{dac_out = }")


# %%
part2(teststart)
