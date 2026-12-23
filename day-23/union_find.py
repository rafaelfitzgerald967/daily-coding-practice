"""Day 23: union-find (disjoint set union).

Tracks which elements belong to the same group. Supports merging two
groups and asking whether two elements are already connected, using
path compression and union by rank for near-constant time per operation.
"""


class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
        self.components = n

    def find(self, x):
        root = x
        while self.parent[root] != root:
            root = self.parent[root]
        # Path compression: point every node on the path at the root.
        while self.parent[x] != root:
            self.parent[x], x = root, self.parent[x]
        return root

    def union(self, a, b):
        ra, rb = self.find(a), self.find(b)
        if ra == rb:
            return False
        if self.rank[ra] < self.rank[rb]:
            ra, rb = rb, ra
        self.parent[rb] = ra
        if self.rank[ra] == self.rank[rb]:
            self.rank[ra] += 1
        self.components -= 1
        return True

    def connected(self, a, b):
        return self.find(a) == self.find(b)


def _test():
    uf = UnionFind(6)
    assert uf.components == 6
    assert not uf.connected(0, 1)

    assert uf.union(0, 1)
    assert uf.union(1, 2)
    assert uf.connected(0, 2)
    assert not uf.connected(0, 3)

    # Re-merging the same group changes nothing.
    assert not uf.union(0, 2)
    assert uf.components == 4

    assert uf.union(3, 4)
    assert uf.union(2, 4)
    assert uf.connected(0, 4)
    assert not uf.connected(0, 5)
    assert uf.components == 2

    print("all tests passed")


if __name__ == "__main__":
    _test()
