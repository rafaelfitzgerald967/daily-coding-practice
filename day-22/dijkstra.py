"""Day 22: Dijkstra 最短路径（带权图，边权非负）。

用最小堆维护「当前已知最短距离」：每次取出距离最小的未定节点，
它不可能再被更短的路径改进（边权非负），于是定稿并松弛其邻居。
复杂度 O((V+E) log V)。
"""
import heapq
import math


def dijkstra(graph, start):
    """graph: {node: [(neighbor, weight), ...]}，返回 {node: 最短距离}。"""
    dist = {node: math.inf for node in graph}
    dist[start] = 0
    heap = [(0, start)]
    while heap:
        d, node = heapq.heappop(heap)
        if d > dist[node]:  # 过期条目，跳过
            continue
        for neighbor, weight in graph.get(node, []):
            nd = d + weight
            if nd < dist.get(neighbor, math.inf):
                dist[neighbor] = nd
                heapq.heappush(heap, (nd, neighbor))
    return dist


if __name__ == "__main__":
    graph = {
        "A": [("B", 4), ("C", 2)],
        "B": [("C", 1), ("D", 5)],
        "C": [("D", 8), ("E", 10)],
        "D": [("E", 2)],
        "E": [],
        "F": [],  # 不可达
    }
    result = dijkstra(graph, "A")
    assert result["A"] == 0
    assert result["C"] == 2
    assert result["B"] == 4
    assert result["D"] == 9   # A->B->D
    assert result["E"] == 11  # A->B->D->E
    assert result["F"] == math.inf
    assert dijkstra({"X": []}, "X") == {"X": 0}
    print("all tests passed:", result)
