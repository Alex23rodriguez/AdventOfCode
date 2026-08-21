from bisect import insort
from copy import deepcopy
from typing import Any

from graph_utils import Graph


# %%
### algs
def dijkstra(G: Graph, s, end=None, log=False):
    dist = {}
    prev = {}
    queue: list[tuple[float, Any]] = []
    remaining = set()
    for v in G:
        dist[v] = float("inf")
        prev[v] = None
        insort(queue, (-dist[v], v), key=lambda k: k[0])
        remaining.add(v)

    dist[s] = 0
    queue = [(d, v) for (d, v) in queue if v != s]
    queue.append((0, s))

    while queue:
        if log:
            print(f"{len(G) - len(queue)} / {len(G)} ({1 - (len(queue)/len(G)):.2%})")

        (_, u) = queue.pop()
        remaining.remove(u)

        if u == end:  # exit early if reached end
            break

        for v in G[u]:
            if v not in remaining:
                continue
            alt = dist[u] + G[u][v]
            if alt < dist[v]:
                dist[v] = alt
                prev[v] = u

                # delete from queue, and add again in order
                queue = [(d2, v2) for (d2, v2) in queue if v2 != v]
                insort(queue, (-alt, v), key=lambda k: k[0])
    return dist, prev


# %%


def floyd_warshall(G: Graph):
    dist = deepcopy(G)
    # KIJ is the correct order
    for k in dist:
        for i in dist:
            for j in dist:
                if dist[i][j] > dist[i][k] + dist[k][j]:
                    dist[i][j] = dist[i][k] + dist[k][j]
    return dist
