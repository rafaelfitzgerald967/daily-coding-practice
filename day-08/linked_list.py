"""Day 8: 链表 (singly linked list).

实现一个单向链表：尾部追加、按值查找、删除首个匹配节点、
原地反转，以及转成 Python 列表。
"""


class Node:
    """链表节点，只存一个值和下一个节点的引用。"""

    def __init__(self, value):
        self.value = value
        self.next = None


class LinkedList:
    """单向链表。"""

    def __init__(self):
        self.head = None

    def append(self, value) -> None:
        """在链表尾部追加一个节点。"""
        node = Node(value)
        if self.head is None:
            self.head = node
            return
        current = self.head
        while current.next is not None:
            current = current.next
        current.next = node

    def find(self, value):
        """找到第一个值为 value 的节点并返回，没找到返回 None。"""
        current = self.head
        while current is not None:
            if current.value == value:
                return current
            current = current.next
        return None

    def remove(self, value) -> bool:
        """删除第一个值为 value 的节点，删掉返回 True，没找到返回 False。"""
        current = self.head
        previous = None
        while current is not None:
            if current.value == value:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                return True
            previous = current
            current = current.next
        return False

    def reverse(self) -> None:
        """原地反转链表。"""
        previous = None
        current = self.head
        while current is not None:
            nxt = current.next
            current.next = previous
            previous = current
            current = nxt
        self.head = previous

    def to_list(self) -> list:
        """按顺序把节点值转成 Python 列表。"""
        values = []
        current = self.head
        while current is not None:
            values.append(current.value)
            current = current.next
        return values


def main() -> None:
    lst = LinkedList()
    for value in [1, 2, 3, 4]:
        lst.append(value)
    print("链表：", lst.to_list())
    lst.reverse()
    print("反转后：", lst.to_list())
    print("查找 2：", lst.find(2).value)
    lst.remove(3)
    print("删除 3 后：", lst.to_list())


if __name__ == "__main__":
    # 自测
    empty = LinkedList()
    assert empty.to_list() == []
    assert empty.find(1) is None
    assert empty.remove(1) is False
    empty.reverse()
    assert empty.to_list() == []

    lst = LinkedList()
    for value in [1, 2, 3, 4]:
        lst.append(value)
    assert lst.to_list() == [1, 2, 3, 4]
    assert lst.find(3).value == 3
    assert lst.find(99) is None

    lst.remove(1)
    assert lst.to_list() == [2, 3, 4]
    assert lst.remove(99) is False
    assert lst.to_list() == [2, 3, 4]

    lst.reverse()
    assert lst.to_list() == [4, 3, 2]
    print("所有自测通过")
    main()
