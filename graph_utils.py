from collections import deque
from typing import Any, Callable, Iterable

deque

Graph = dict[Any, dict[Any, float]]


def iden_cross(d) -> Graph:
    G = {}
    for i in d:
        G[i] = {}
        for j in d:
            G[i][j] = 1 if j in d[i] else float("inf")
        G[i][i] = 0
    return G


def bfs(init: Any, get_children: Callable[[Any], Iterable[Any]], goal: Any):
    """Gets a shortest path using Breath First Search"""
    if init == goal:
        return ()

    queue: deque[tuple[Any, ...]] = deque([(init,)])
    while True:
        hist = queue.popleft()
        for child in get_children(hist[-1]):
            curr = hist + (child,)
            if child == goal:
                return curr

            queue.append(curr)


def dfs(init: Any, get_children: Callable[[Any], Iterable[Any]], goal: Any):
    """Gets all paths using Depth First Search"""

    def _dfs(curr: Any, curr_hist: list, all_histories: list):
        local_hist = curr_hist + [curr]
        if curr == goal:
            all_histories.append(local_hist)
            return

        for child in get_children(curr):
            _dfs(child, local_hist, all_histories)

    all_histories = []
    _dfs(init, [], all_histories)
    return all_histories
