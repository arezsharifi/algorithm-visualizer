"""Graph data structure and traversal / shortest-path algorithms."""

from collections import deque
from math import inf
from typing import Hashable


class Graph:
    """Adjacency-list graph. Edges have numeric weights."""

    def __init__(self, directed: bool = False) -> None:
        self.directed = directed
        self.adjacency: dict[Hashable, list[tuple[Hashable, float]]] = {}

    def add_vertex(self, vertex: Hashable) -> None:
        self.adjacency.setdefault(vertex, [])

    def add_edge(self, source: Hashable, target: Hashable, weight: float = 1) -> None:
        self.add_vertex(source)
        self.add_vertex(target)
        self.adjacency[source].append((target, weight))
        if not self.directed:
            self.adjacency[target].append((source, weight))

    @property
    def vertices(self) -> tuple[Hashable, ...]:
        return tuple(self.adjacency)

    def neighbors(self, vertex: Hashable) -> tuple[tuple[Hashable, float], ...]:
        return tuple(self.adjacency.get(vertex, ()))


def bfs(graph: Graph, start: Hashable) -> list[Hashable]:
    """Return vertices in breadth-first traversal order."""
    if start not in graph.adjacency:
        raise KeyError(f"unknown start vertex: {start!r}")
    visited, order = {start}, []
    queue = deque([start])
    while queue:
        vertex = queue.popleft()
        order.append(vertex)
        for neighbor, _ in graph.neighbors(vertex):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    return order


def dfs(graph: Graph, start: Hashable) -> list[Hashable]:
    """Return vertices in depth-first traversal order."""
    if start not in graph.adjacency:
        raise KeyError(f"unknown start vertex: {start!r}")
    visited, order, stack = set(), [], [start]
    while stack:
        vertex = stack.pop()
        if vertex in visited:
            continue
        visited.add(vertex)
        order.append(vertex)
        for neighbor, _ in reversed(graph.neighbors(vertex)):
            if neighbor not in visited:
                stack.append(neighbor)
    return order


def dijkstra(graph: Graph, start: Hashable) -> dict[Hashable, float]:
    """Compute shortest distances from start; edge weights must be non-negative."""
    import heapq
    if start not in graph.adjacency:
        raise KeyError(f"unknown start vertex: {start!r}")
    if any(w < 0 for edges in graph.adjacency.values() for _, w in edges):
        raise ValueError("Dijkstra's algorithm does not support negative weights")
    distances = {vertex: inf for vertex in graph.vertices}
    distances[start] = 0
    heap, counter = [(0, 0, start)], 1
    while heap:
        distance, _, vertex = heapq.heappop(heap)
        if distance != distances[vertex]:
            continue
        for neighbor, weight in graph.neighbors(vertex):
            candidate = distance + weight
            if candidate < distances[neighbor]:
                distances[neighbor] = candidate
                heapq.heappush(heap, (candidate, counter, neighbor))
                counter += 1
    return distances


def bellman_ford(graph: Graph, start: Hashable) -> dict[Hashable, float]:
    """Compute shortest distances; raise ValueError for a reachable negative cycle."""
    if start not in graph.adjacency:
        raise KeyError(f"unknown start vertex: {start!r}")
    distances = {vertex: inf for vertex in graph.vertices}
    distances[start] = 0
    edges = [(u, v, w) for u, ns in graph.adjacency.items() for v, w in ns]
    for _ in range(max(0, len(graph.vertices) - 1)):
        changed = False
        for source, target, weight in edges:
            if distances[source] != inf and distances[source] + weight < distances[target]:
                distances[target] = distances[source] + weight
                changed = True
        if not changed:
            break
    for source, target, weight in edges:
        if distances[source] != inf and distances[source] + weight < distances[target]:
            raise ValueError("graph contains a reachable negative-weight cycle")
    return distances
