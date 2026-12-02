"""Small command-line demonstrations of the included algorithms."""

from .dynamic_programming import kadane, longest_common_subsequence
from .graph import Graph, bellman_ford, bfs, dfs, dijkstra


def main() -> None:
    graph = Graph(directed=True)
    graph.add_edge("A", "B", 4)
    graph.add_edge("A", "C", 1)
    graph.add_edge("C", "B", 2)
    graph.add_edge("B", "D", 1)
    graph.add_edge("C", "D", 5)

    print("Graph algorithms")
    print("BFS:", bfs(graph, "A"))
    print("DFS:", dfs(graph, "A"))
    print("Dijkstra:", dijkstra(graph, "A"))

    weighted = Graph(directed=True)
    weighted.add_edge("S", "A", 4)
    weighted.add_edge("S", "B", 5)
    weighted.add_edge("A", "B", -2)
    weighted.add_edge("B", "T", 3)
    print("Bellman-Ford:", bellman_ford(weighted, "S"))

    print("\nDynamic programming")
    print("Kadane:", kadane([-2, 1, -3, 4, -1, 2, 1, -5, 4]))
    print("LCS:", longest_common_subsequence("algorithm", "logarithm"))


if __name__ == "__main__":
    main()
