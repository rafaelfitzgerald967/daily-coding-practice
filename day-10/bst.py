"""Day 10: binary search tree (二叉搜索树).

A minimal BST: insert, search (contains) and in-order traversal.
In-order traversal of a BST visits keys in sorted order.
Duplicate keys are ignored on insert.
"""

from __future__ import annotations


class Node:
    def __init__(self, key: int):
        self.key = key
        self.left: Node | None = None
        self.right: Node | None = None


class BinarySearchTree:
    def __init__(self) -> None:
        self.root: Node | None = None

    def insert(self, key: int) -> None:
        """Insert key; duplicates are ignored."""
        if self.root is None:
            self.root = Node(key)
            return
        node = self.root
        while True:
            if key == node.key:
                return
            if key < node.key:
                if node.left is None:
                    node.left = Node(key)
                    return
                node = node.left
            else:
                if node.right is None:
                    node.right = Node(key)
                    return
                node = node.right

    def contains(self, key: int) -> bool:
        """Return True if key is in the tree."""
        node = self.root
        while node is not None:
            if key == node.key:
                return True
            node = node.left if key < node.key else node.right
        return False

    def inorder(self) -> list[int]:
        """Return keys in sorted (in-order) order."""
        result: list[int] = []

        def walk(node: Node | None) -> None:
            if node is None:
                return
            walk(node.left)
            result.append(node.key)
            walk(node.right)

        walk(self.root)
        return result


def _self_test() -> None:
    # Empty tree.
    empty = BinarySearchTree()
    assert empty.inorder() == []
    assert empty.contains(1) is False

    # Insert and traverse: in-order must be sorted.
    bst = BinarySearchTree()
    for key in [5, 3, 7, 2, 4, 6, 8]:
        bst.insert(key)
    assert bst.inorder() == [2, 3, 4, 5, 6, 7, 8]

    # Search: present and absent keys.
    assert bst.contains(4) is True
    assert bst.contains(7) is True
    assert bst.contains(9) is False
    assert bst.contains(1) is False

    # Duplicate insert is ignored and does not change the tree.
    bst.insert(5)
    bst.insert(3)
    assert bst.inorder() == [2, 3, 4, 5, 6, 7, 8]

    # Single-node tree.
    single = BinarySearchTree()
    single.insert(10)
    assert single.inorder() == [10]
    assert single.contains(10) is True
    assert single.contains(0) is False

    print("All BST self-tests passed.")


if __name__ == "__main__":
    _self_test()
    demo = BinarySearchTree()
    for key in [5, 3, 7, 2, 4, 6, 8]:
        demo.insert(key)
    print("inorder:", demo.inorder())
    print("contains 4:", demo.contains(4))
    print("contains 9:", demo.contains(9))
