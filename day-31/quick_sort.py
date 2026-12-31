"""Day 31: quick sort.

Quick sort picks a pivot, partitions values into smaller / equal / larger,
then recursively sorts the smaller and larger parts.
Average time: O(n log n). Worst case: O(n^2) on already-sorted input
when a poor pivot is chosen; using the middle element helps here.
"""


def quick_sort(values):
    """Return a new sorted list without modifying the input."""
    if len(values) <= 1:
        return list(values)

    pivot = values[len(values) // 2]
    smaller = [v for v in values if v < pivot]
    equal = [v for v in values if v == pivot]
    larger = [v for v in values if v > pivot]
    return quick_sort(smaller) + equal + quick_sort(larger)


if __name__ == "__main__":
    assert quick_sort([]) == []
    assert quick_sort([1]) == [1]
    assert quick_sort([3, 1, 2]) == [1, 2, 3]
    assert quick_sort([5, -1, 3, 3, 0]) == [-1, 0, 3, 3, 5]
    assert quick_sort([9, 7, 5, 3, 1]) == [1, 3, 5, 7, 9]
    data = [4, 2, 4, 1]
    assert quick_sort(data) == [1, 2, 4, 4]
    assert data == [4, 2, 4, 1]  # input is not modified
    print("quick sort: all tests passed")
    print(quick_sort([3, 6, 1, 8, 2, 5]))
