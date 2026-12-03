"""Day 3: 二分查找 (binary search)

在已排序的列表中查找目标值：每次取中间元素比较，
比目标大就往左半边找，比目标小就往右半边找，
相等就返回下标，找不到返回 -1。
"""


def binary_search(nums: list[int], target: int) -> int:
    """迭代版二分查找：找到返回下标，否则返回 -1。"""
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1


def binary_search_recursive(nums: list[int], target: int,
                            left: int = 0, right: int | None = None) -> int:
    """递归版二分查找：找到返回下标，否则返回 -1。"""
    if right is None:
        right = len(nums) - 1
    if left > right:
        return -1
    mid = (left + right) // 2
    if nums[mid] == target:
        return mid
    if nums[mid] < target:
        return binary_search_recursive(nums, target, mid + 1, right)
    return binary_search_recursive(nums, target, left, mid - 1)


if __name__ == "__main__":
    # 少量 assert 自测
    assert binary_search([1, 3, 5, 7, 9, 11], 7) == 3
    assert binary_search([1, 3, 5, 7, 9, 11], 1) == 0
    assert binary_search([1, 3, 5, 7, 9, 11], 11) == 5
    assert binary_search([1, 3, 5, 7, 9, 11], 4) == -1
    assert binary_search([1, 3, 5, 7, 9, 11], 12) == -1
    assert binary_search([], 1) == -1
    assert binary_search([5], 5) == 0
    assert binary_search([5], 6) == -1
    assert binary_search_recursive([1, 3, 5, 7, 9, 11], 9) == 4
    assert binary_search_recursive([1, 3, 5, 7, 9, 11], 2) == -1
    assert binary_search_recursive([], 1) == -1
    print("自测全部通过")

    nums = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
    for target in [23, 2, 91, 15]:
        print(f"{target} 的下标：{binary_search(nums, target)}")
