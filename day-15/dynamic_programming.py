"""Day 15: 动态规划 (Dynamic Programming)

动态规划把大问题拆成重叠的小问题，先算小问题的答案存进表里，
大问题直接查表组合，避免重复计算。

两个经典例子：
- 爬楼梯：爬 n 阶，每次走 1 或 2 阶，共有多少种走法。
- 凑硬币：用给定面额的硬币凑出金额，最少需要几枚。
"""

from __future__ import annotations


def climb_stairs(n: int) -> int:
    """爬 n 阶楼梯，每次走 1 或 2 阶，返回走法总数。

    到达第 i 阶的方法数 = 到达第 i-1 阶 + 到达第 i-2 阶，
    因为最后一步要么从 i-1 走 1 阶，要么从 i-2 走 2 阶。
    """
    if n < 0:
        raise ValueError("n 不能为负数")
    if n <= 1:
        return 1
    prev2, prev1 = 1, 1  # 到达第 0 阶、第 1 阶的方法数
    for _ in range(2, n + 1):
        prev2, prev1 = prev1, prev1 + prev2
    return prev1


def coin_change(coins: list[int], amount: int) -> int:
    """用 coins 里的面额凑出 amount，最少需要几枚硬币。

    每种面额不限量。凑不出返回 -1。
    dp[x] 表示凑出金额 x 的最少硬币数：
    dp[x] = min(dp[x - coin] + 1)，对每个不超过 x 的面额取最小。
    """
    if amount < 0:
        raise ValueError("amount 不能为负数")
    unreachable = amount + 1  # 比任何可行答案都大，当作无穷大
    dp = [unreachable] * (amount + 1)
    dp[0] = 0
    for x in range(1, amount + 1):
        for coin in coins:
            if coin <= x:
                dp[x] = min(dp[x], dp[x - coin] + 1)
    return dp[amount] if dp[amount] != unreachable else -1


if __name__ == "__main__":
    # 少量 assert 自测
    assert climb_stairs(0) == 1
    assert climb_stairs(1) == 1
    assert climb_stairs(2) == 2   # 1+1、2
    assert climb_stairs(3) == 3   # 1+1+1、1+2、2+1
    assert climb_stairs(5) == 8
    assert climb_stairs(10) == 89

    assert coin_change([1, 2, 5], 0) == 0
    assert coin_change([1, 2, 5], 11) == 3    # 5 + 5 + 1
    assert coin_change([1, 2, 5], 3) == 2     # 2 + 1
    assert coin_change([2], 3) == -1          # 凑不出
    assert coin_change([1, 3, 4], 6) == 2     # 3 + 3，贪心会选 4+1+1 共 3 枚
    assert coin_change([5, 10], 15) == 2
    print("自测全部通过")

    print(f"爬 10 阶楼梯共有 {climb_stairs(10)} 种走法")
    print(f"用 [1, 2, 5] 凑 11 最少需要 {coin_change([1, 2, 5], 11)} 枚硬币")
    print(f"用 [1, 3, 4] 凑 6 最少需要 {coin_change([1, 3, 4], 6)} 枚硬币")
