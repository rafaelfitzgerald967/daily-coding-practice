"""Day 5: 斐波那契数列 (Fibonacci)

斐波那契数列从 0、1 开始，往后每一项都是前两项之和：
0, 1, 1, 2, 3, 5, 8, 13, 21, 34, ...

朴素递归会把同一个子问题算很多遍，时间复杂度是指数级的；
加了缓存（记忆化）之后每个值只算一次；迭代法只保留前两项，
空间只要 O(1)。三种写法结果相同，效率差别很大。
"""


def fib_recursive(n: int) -> int:
    """朴素递归：第 n 项（n 从 0 开始）。"""
    if n < 0:
        raise ValueError("n 不能为负数")
    if n < 2:
        return n
    return fib_recursive(n - 1) + fib_recursive(n - 2)


def fib_memoized(n: int, _cache: dict[int, int] | None = None) -> int:
    """记忆化递归：算过的值存进缓存，不重复计算。"""
    if n < 0:
        raise ValueError("n 不能为负数")
    if _cache is None:
        _cache = {0: 0, 1: 1}
    if n not in _cache:
        _cache[n] = fib_memoized(n - 1, _cache) + fib_memoized(n - 2, _cache)
    return _cache[n]


def fib_iterative(n: int) -> int:
    """迭代法：第 n 项，只保留前两项，空间 O(1)。"""
    if n < 0:
        raise ValueError("n 不能为负数")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def fib_sequence(count: int) -> list[int]:
    """返回前 count 项组成的列表。"""
    if count < 0:
        raise ValueError("count 不能为负数")
    return [fib_iterative(i) for i in range(count)]


if __name__ == "__main__":
    # 少量 assert 自测
    expected = [0, 1, 1, 2, 3, 5, 8, 13, 21, 34, 55, 89, 144]
    assert fib_sequence(13) == expected
    assert fib_sequence(0) == []
    assert fib_sequence(1) == [0]
    for n in range(13):
        assert fib_recursive(n) == expected[n]
        assert fib_memoized(n) == expected[n]
        assert fib_iterative(n) == expected[n]
    assert fib_iterative(30) == 832040
    assert fib_memoized(30) == 832040
    try:
        fib_iterative(-1)
    except ValueError:
        pass
    else:
        raise AssertionError("负数 n 应抛出 ValueError")
    print("自测全部通过")

    n = 10
    print(f"前 {n} 项：{fib_sequence(n)}")
    print(f"第 30 项：{fib_iterative(30)}")
