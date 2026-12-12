"""Day 12: 栈与括号匹配 (Stack & Balanced Parentheses)

栈是一种后进先出（LIFO）的数据结构：最后放进去的元素最先
被取出来，就像一摞盘子，只能从最上面拿。

括号匹配是栈最经典的应用：从左往右扫描字符串，遇到左括号
就压栈，遇到右括号就看栈顶是不是对应的左括号——是就弹出，
不是或栈已空就说明不匹配。扫完后栈必须为空，才算完全匹配。
"""

from __future__ import annotations


class Stack:
    """用列表实现的一个简单栈。"""

    def __init__(self) -> None:
        self._items: list = []

    def push(self, item) -> None:
        """把元素压入栈顶。"""
        self._items.append(item)

    def pop(self):
        """弹出并返回栈顶元素；空栈时抛出 IndexError。"""
        if self.is_empty():
            raise IndexError("pop from empty stack")
        return self._items.pop()

    def peek(self):
        """返回栈顶元素但不弹出；空栈时抛出 IndexError。"""
        if self.is_empty():
            raise IndexError("peek from empty stack")
        return self._items[-1]

    def is_empty(self) -> bool:
        return not self._items

    def __len__(self) -> int:
        return len(self._items)


_PAIRS = {")": "(", "]": "[", "}": "{"}


def is_balanced(text: str) -> bool:
    """检查字符串里的 () [] {} 是否完全配对。

    只关心括号字符，其他字符直接跳过。
    """
    stack = Stack()
    for ch in text:
        if ch in "([{":
            stack.push(ch)
        elif ch in _PAIRS:
            if stack.is_empty() or stack.pop() != _PAIRS[ch]:
                return False
    return stack.is_empty()


def reverse_string(text: str) -> str:
    """用栈把字符串反转：全部压栈，再逐个弹出即为逆序。"""
    stack = Stack()
    for ch in text:
        stack.push(ch)
    out = []
    while not stack.is_empty():
        out.append(stack.pop())
    return "".join(out)


if __name__ == "__main__":
    # 少量 assert 自测
    s = Stack()
    assert s.is_empty() and len(s) == 0
    s.push(1)
    s.push(2)
    assert len(s) == 2 and s.peek() == 2
    assert s.pop() == 2 and s.pop() == 1
    assert s.is_empty()
    try:
        s.pop()
    except IndexError:
        pass
    else:
        raise AssertionError("空栈 pop 应抛出 IndexError")

    assert is_balanced("()") is True
    assert is_balanced("([])") is True
    assert is_balanced("{[()]}") is True
    assert is_balanced("a + (b * [c - {d}])") is True
    assert is_balanced("") is True
    assert is_balanced("(") is False
    assert is_balanced(")") is False
    assert is_balanced("([)]") is False
    assert is_balanced("{[}]") is False
    assert is_balanced("((())") is False
    assert is_balanced("())") is False

    assert reverse_string("abc") == "cba"
    assert reverse_string("") == ""
    assert reverse_string("hello") == "olleh"
    print("自测全部通过")

    print(f"'(a + [b]) * {{c}}' 匹配：{is_balanced('(a + [b]) * {c}')}")
    print(f"'([)]' 匹配：{is_balanced('([)]')}")
    print(f"'hello' 反转：{reverse_string('hello')}")
