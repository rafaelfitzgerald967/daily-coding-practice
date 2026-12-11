"""Day 11: 素数判断与埃拉托斯特尼筛法 (Prime Numbers & Sieve of Eratosthenes)

素数是大于 1 且只有 1 和自身两个因数的自然数。

判断单个素数最直接的办法是试除：n 若能被 2 到 √n 之间的
任何整数整除，就不是素数；只需要试到 √n，因为若 n = a × b，
a、b 中至少有一个不大于 √n。

要一次性找出某个范围内的全部素数，逐个试除就太慢了，
埃拉托斯特尼筛法更快：从 2 开始，把每个素数的倍数划掉，
剩下的就是素数。

"""

from __future__ import annotations

import math


def is_prime(n: int) -> bool:
    """判断 n 是否为素数（试除法，只需试到 √n）。"""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    limit = math.isqrt(n)
    for d in range(3, limit + 1, 2):
        if n % d == 0:
            return False
    return True


def sieve(limit: int) -> list[int]:
    """埃拉托斯特尼筛法：返回所有不大于 limit 的素数。"""
    if limit < 2:
        return []
    is_composite = [False] * (limit + 1)
    is_composite[0] = is_composite[1] = True
    for p in range(2, math.isqrt(limit) + 1):
        if not is_composite[p]:
            for multiple in range(p * p, limit + 1, p):
                is_composite[multiple] = True
    return [n for n in range(2, limit + 1) if not is_composite[n]]


def nth_prime(n: int) -> int:
    """返回第 n 个素数（n 从 1 开始：2 是第 1 个素数）。"""
    if n < 1:
        raise ValueError("n 必须大于等于 1")
    if n <= 5:
        return [2, 3, 5, 7, 11][n - 1]
    # 素数定理给出的上界：n >= 6 时第 n 个素数 < n(ln n + ln ln n)
    bound = int(n * (math.log(n) + math.log(math.log(n)))) + 3
    primes = sieve(bound)
    return primes[n - 1]


if __name__ == "__main__":
    # 少量 assert 自测
    assert is_prime(2) is True
    assert is_prime(3) is True
    assert is_prime(17) is True
    assert is_prime(97) is True
    assert is_prime(1) is False
    assert is_prime(0) is False
    assert is_prime(-7) is False
    assert is_prime(4) is False
    assert is_prime(9) is False
    assert is_prime(91) is False  # 91 = 7 × 13
    assert is_prime(100) is False

    assert sieve(1) == []
    assert sieve(2) == [2]
    assert sieve(10) == [2, 3, 5, 7]
    assert sieve(30) == [2, 3, 5, 7, 11, 13, 17, 19, 23, 29]
    assert len(sieve(100)) == 25
    assert sieve(100)[-1] == 97

    assert nth_prime(1) == 2
    assert nth_prime(2) == 3
    assert nth_prime(5) == 11
    assert nth_prime(6) == 13
    assert nth_prime(10) == 29
    assert nth_prime(25) == 97
    assert nth_prime(100) == 541

    print("自测全部通过")

    print(f"100 以内的素数：{sieve(100)}")
    print(f"第 100 个素数是：{nth_prime(100)}")
    print(f"97 是素数：{is_prime(97)}，91 是素数：{is_prime(91)}")
