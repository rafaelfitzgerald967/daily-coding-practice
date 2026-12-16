"""Day 16: merge sort.

Split the list in half, sort each half recursively, then merge the
two sorted halves. Runs in O(n log n) time and O(n) extra space.
"""


def merge(left, right):
    result = []
    i = j = 0
    while i < len(left) and j < len(right):
        if left[i] <= right[j]:
            result.append(left[i])
            i += 1
        else:
            result.append(right[j])
            j += 1
    result.extend(left[i:])
    result.extend(right[j:])
    return result


def merge_sort(values):
    if len(values) <= 1:
        return list(values)
    mid = len(values) // 2
    return merge(merge_sort(values[:mid]), merge_sort(values[mid:]))


if __name__ == "__main__":
    assert merge_sort([]) == []
    assert merge_sort([1]) == [1]
    assert merge_sort([5, 2, 8, 1, 9, 3]) == [1, 2, 3, 5, 8, 9]
    assert merge_sort([3, 3, 1, -2, 0]) == [-2, 0, 1, 3, 3]
    assert merge_sort([9, 7, 5, 3, 1]) == [1, 3, 5, 7, 9]
    print("All tests passed:", merge_sort([5, 2, 8, 1, 9, 3]))
