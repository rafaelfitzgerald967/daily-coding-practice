"""Day 17: heap and top-k.

Use a min-heap of size k to keep the k largest numbers seen so far.
The heap root is always the smallest among those k, so a new number
only enters when it beats that root. Time: O(n log k), space: O(k).
"""

import heapq


def top_k(numbers, k):
    """Return the k largest values in descending order."""
    if k <= 0:
        return []
    heap = []
    for value in numbers:
        if len(heap) < k:
            heapq.heappush(heap, value)
        elif value > heap[0]:
            heapq.heapreplace(heap, value)
    return sorted(heap, reverse=True)


def kth_largest(numbers, k):
    """Return the k-th largest value (1-based), or None if absent."""
    result = top_k(numbers, k)
    return result[-1] if len(result) == k else None


if __name__ == "__main__":
    data = [3, 1, 5, 12, 2, 11, 7, 5]
    assert top_k(data, 3) == [12, 11, 7]
    assert top_k(data, 1) == [12]
    assert top_k(data, 0) == []
    assert top_k([], 3) == []
    assert top_k([4, 4, 4], 2) == [4, 4]
    assert top_k([-5, -1, -9], 2) == [-1, -5]
    assert kth_largest(data, 2) == 11
    assert kth_largest(data, 99) is None
    print("data:", data)
    print("top 3:", top_k(data, 3))
    print("2nd largest:", kth_largest(data, 2))
    print("all tests passed")
