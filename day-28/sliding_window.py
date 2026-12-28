"""Day 28: Sliding window - longest substring without repeating characters.

Use two pointers (left, right) to maintain a window with all distinct
characters. A dict records the last index of each character; when a
repeat appears inside the window, jump `left` past its previous
occurrence. Each character is visited once, so time is O(n).
"""


def longest_unique_substring(s: str) -> str:
    """Return the longest substring of s with no repeating characters.

    Ties are resolved by returning the first such substring.
    """
    last_seen: dict[str, int] = {}
    left = 0
    best_start, best_len = 0, 0
    for right, ch in enumerate(s):
        if ch in last_seen and last_seen[ch] >= left:
            left = last_seen[ch] + 1
        last_seen[ch] = right
        if right - left + 1 > best_len:
            best_start, best_len = left, right - left + 1
    return s[best_start:best_start + best_len]


def max_window_sum(nums: list[int], k: int) -> int:
    """Return the maximum sum of any contiguous subarray of length k."""
    if k <= 0 or k > len(nums):
        raise ValueError("k must be between 1 and len(nums)")
    window = sum(nums[:k])
    best = window
    for i in range(k, len(nums)):
        window += nums[i] - nums[i - k]
        best = max(best, window)
    return best


if __name__ == "__main__":
    assert longest_unique_substring("abcabcbb") == "abc"
    assert longest_unique_substring("bbbbb") == "b"
    assert longest_unique_substring("pwwkew") == "wke"
    assert longest_unique_substring("") == ""
    assert longest_unique_substring("abcdef") == "abcdef"
    assert longest_unique_substring("abba") == "ab"

    assert max_window_sum([2, 1, 5, 1, 3, 2], 3) == 9
    assert max_window_sum([1, 2, 3], 1) == 3
    assert max_window_sum([-1, -2, -3], 2) == -3

    print("All tests passed.")
    print(longest_unique_substring("pwwkew"))  # wke
