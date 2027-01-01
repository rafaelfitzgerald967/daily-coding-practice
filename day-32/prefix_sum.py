"""Day 32: prefix sum for range-sum queries."""


class PrefixSum:
    def __init__(self, nums):
        self.prefix = [0]
        for n in nums:
            self.prefix.append(self.prefix[-1] + n)

    def range_sum(self, left, right):
        """Sum of nums[left:right+1], inclusive."""
        if left > right:
            return 0
        return self.prefix[right + 1] - self.prefix[left]


if __name__ == "__main__":
    ps = PrefixSum([2, 4, 6, 8, 10])
    assert ps.range_sum(0, 4) == 30
    assert ps.range_sum(1, 3) == 18
    assert ps.range_sum(2, 2) == 6
    assert ps.range_sum(3, 1) == 0
    assert PrefixSum([]).range_sum(0, -1) == 0
    print("all tests passed")
