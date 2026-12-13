"""Day 13: 队列与广度优先搜索 (Queue & Breadth-First Search)

队列是一种先进先出（FIFO）的数据结构：最先放进去的元素最先
被取出来，就像排队买票，先到的人先买。

广度优先搜索（BFS）是队列的经典应用：从起点出发，先访问
所有距离为 1 的邻居，再访问距离为 2 的，一层一层往外扩。
用队列保存待访问的节点，天然保证先发现的先处理。
"""

from __future__ import annotations

from collections import deque


class Queue:
    """用 deque 实现的一个简单队列。"""

    def __init__(self) -> None:
        self._items: deque = deque()

    def enqueue(self, item) -> None:
        """把元素加入队尾。"""
        self._items.append(item)

    def dequeue(self):
        """取出并返回队首元素；空队列时抛出 IndexError。"""
        if self.is_empty():
            raise IndexError("dequeue from empty queue")
        return self._items.popleft()

    def peek(self):
        """返回队首元素但不取出；空队列时抛出 IndexError。"""
        if self.is_empty():
            raise IndexError("peek from empty queue")
        return self._items[0]

    def is_empty(self) -> bool:
        return not self._items

    def __len__(self) -> int:
        return len(self._items)


def breadth_first_search(graph: dict, start) -> list:
    """从 start 出发做广度优先搜索，返回访问顺序。

    graph 是邻接表：{节点: [邻居, ...]}。
    """
    visited = {start}
    order = []
    queue = Queue()
    queue.enqueue(start)
    while not queue.is_empty():
        node = queue.dequeue()
        order.append(node)
        for neighbor in graph.get(node, []):
            if neighbor not in visited:
                visited.add(neighbor)
                queue.enqueue(neighbor)
    return order


if __name__ == "__main__":
    # 少量 assert 自测
    q = Queue()
    assert q.is_empty() and len(q) == 0
    q.enqueue(1)
    q.enqueue(2)
    q.enqueue(3)
    assert len(q) == 3 and q.peek() == 1
    assert q.dequeue() == 1 and q.dequeue() == 2
    assert len(q) == 1
    q.enqueue(4)
    assert q.dequeue() == 3 and q.dequeue() == 4
    assert q.is_empty()
    try:
        q.dequeue()
    except IndexError:
        pass
    else:
        raise AssertionError("空队列 dequeue 应抛出 IndexError")

    graph = {
        "A": ["B", "C"],
        "B": ["D", "E"],
        "C": ["F"],
        "D": [],
        "E": ["F"],
        "F": [],
    }
    # 从 A 出发：一层一层往外访问
    assert breadth_first_search(graph, "A") == ["A", "B", "C", "D", "E", "F"]
    assert breadth_first_search(graph, "C") == ["C", "F"]
    assert breadth_first_search(graph, "F") == ["F"]
    # 不连通的节点不会被访问到
    assert "A" not in breadth_first_search(graph, "B")
    print("自测全部通过")

    print(f"从 A 出发的 BFS 顺序：{breadth_first_search(graph, 'A')}")
    print(f"从 C 出发的 BFS 顺序：{breadth_first_search(graph, 'C')}")
