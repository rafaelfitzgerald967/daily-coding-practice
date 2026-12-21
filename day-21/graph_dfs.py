"""Day 21: graph depth-first search (DFS)."""


def dfs(graph: dict[str, list[str]], start: str) -> list[str]:
    """Return nodes reachable from start in DFS preorder (iterative)."""
    visited: set[str] = set()
    order: list[str] = []
    stack = [start]
    while stack:
        node = stack.pop()
        if node in visited:
            continue
        visited.add(node)
        order.append(node)
        # Push neighbours reversed so they are visited in listed order.
        for neighbour in reversed(graph.get(node, [])):
            if neighbour not in visited:
                stack.append(neighbour)
    return order


def has_path(graph: dict[str, list[str]], start: str, target: str) -> bool:
    return target in dfs(graph, start)


if __name__ == "__main__":
    graph = {
        "A": ["B", "C"],
        "B": ["D", "E"],
        "C": ["F"],
        "D": [],
        "E": ["F"],
        "F": [],
        "G": [],
    }
    assert dfs(graph, "A") == ["A", "B", "D", "E", "F", "C"]
    assert dfs(graph, "C") == ["C", "F"]
    assert dfs(graph, "G") == ["G"]
    assert has_path(graph, "A", "F") is True
    assert has_path(graph, "C", "B") is False
    print("DFS from A:", " -> ".join(dfs(graph, "A")))
    print("All tests passed.")
