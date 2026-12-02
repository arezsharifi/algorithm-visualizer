import math
import unittest

from algorithm_visualizer.graph import Graph, bellman_ford, bfs, dfs, dijkstra


class GraphAlgorithmTests(unittest.TestCase):
    def setUp(self):
        self.graph = Graph(directed=True)
        self.graph.add_edge("A", "B", 4)
        self.graph.add_edge("A", "C", 1)
        self.graph.add_edge("C", "B", 2)
        self.graph.add_edge("B", "D", 1)

    def test_bfs_order(self):
        self.assertEqual(bfs(self.graph, "A"), ["A", "B", "C", "D"])

    def test_dfs_visits_reachable_vertices(self):
        self.assertEqual(set(dfs(self.graph, "A")), {"A", "B", "C", "D"})

    def test_dijkstra_shortest_paths(self):
        result = dijkstra(self.graph, "A")
        self.assertEqual(result["D"], 4)
        self.assertTrue(math.isinf(result.get("missing", math.inf)))

    def test_dijkstra_rejects_negative_edges(self):
        graph = Graph(directed=True)
        graph.add_edge("A", "B", -1)
        with self.assertRaises(ValueError):
            dijkstra(graph, "A")

    def test_bellman_ford_with_negative_edge(self):
        graph = Graph(directed=True)
        graph.add_edge("S", "A", 4)
        graph.add_edge("A", "B", -2)
        graph.add_edge("B", "T", 3)
        self.assertEqual(bellman_ford(graph, "S")["T"], 5)

    def test_bellman_ford_detects_reachable_negative_cycle(self):
        graph = Graph(directed=True)
        graph.add_edge("S", "A", 1)
        graph.add_edge("A", "B", -2)
        graph.add_edge("B", "A", -2)
        with self.assertRaises(ValueError):
            bellman_ford(graph, "S")


if __name__ == "__main__":
    unittest.main()
