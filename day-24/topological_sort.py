"""Day 24: Topological sort (Kahn's algorithm).

Given a directed acyclic graph (DAG), produce an ordering of the nodes
such that every edge u -> v places u before v.  Useful for task
scheduling with dependencies.  Raises ValueError if the graph has a cycle.
"""

from collections import deque


def topological_sort(graph):
    """Return a topological ordering of `graph` (dict node -> neighbours).

    Nodes that only appear as neighbours are included too.
    """
    indegree = {node: 0 for node in graph}
    for neighbours in graph.values():
        for node in neighbours:
            indegree.setdefault(node, 0)
            indegree[node] += 1

    queue = deque(sorted(n for n, d in indegree.items() if d == 0))
    order = []
    while queue:
        node = queue.popleft()
        order.append(node)
        for neighbour in graph.get(node, []):
            indegree[neighbour] -= 1
            if indegree[neighbour] == 0:
                queue.append(neighbour)

    if len(order) != len(indegree):
        raise ValueError("graph contains a cycle")
    return order


if __name__ == "__main__":
    # Course prerequisites: take "math" before "physics", etc.
    courses = {
        "math": ["physics", "cs"],
        "physics": ["engineering"],
        "cs": ["engineering"],
        "english": [],
    }
    result = topological_sort(courses)
    pos = {node: i for i, node in enumerate(result)}
    for node, neighbours in courses.items():
        for neighbour in neighbours:
            assert pos[node] < pos[neighbour]

    assert topological_sort({}) == []
    assert topological_sort({"a": []}) == ["a"]
    assert topological_sort({"a": ["b"], "b": ["c"]}) == ["a", "b", "c"]

    try:
        topological_sort({"a": ["b"], "b": ["a"]})
        raise AssertionError("expected ValueError for cyclic graph")
    except ValueError:
        pass

    print("topological order:", " -> ".join(result))
    print("all tests passed")
