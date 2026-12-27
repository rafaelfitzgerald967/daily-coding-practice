"""Day 27: KMP string matching.

Find all occurrences of a pattern in a text in O(n + m) time.
The key idea is the prefix function (failure table): pi[i] is the
length of the longest proper prefix of pattern[:i+1] that is also
a suffix of it. On a mismatch, fall back to pi[j-1] instead of
restarting the pattern from scratch, so the text pointer never
moves backwards.
"""


def prefix_function(pattern: str) -> list[int]:
    """Return the KMP prefix function (failure table) for pattern."""
    pi = [0] * len(pattern)
    j = 0  # length of current longest prefix match
    for i in range(1, len(pattern)):
        while j > 0 and pattern[i] != pattern[j]:
            j = pi[j - 1]
        if pattern[i] == pattern[j]:
            j += 1
        pi[i] = j
    return pi


def kmp_search(text: str, pattern: str) -> list[int]:
    """Return the start indices of all occurrences of pattern in text.

    Overlapping occurrences are included. An empty pattern matches
    at every position, mirroring str.find semantics loosely; here
    we return [] to keep the exercise simple.
    """
    if not pattern or len(pattern) > len(text):
        return []
    pi = prefix_function(pattern)
    result = []
    j = 0  # number of pattern characters matched so far
    for i, ch in enumerate(text):
        while j > 0 and ch != pattern[j]:
            j = pi[j - 1]
        if ch == pattern[j]:
            j += 1
        if j == len(pattern):
            result.append(i - j + 1)
            j = pi[j - 1]  # allow overlapping matches
    return result


if __name__ == "__main__":
    assert prefix_function("ababaca") == [0, 0, 1, 2, 3, 0, 1]
    assert prefix_function("aaaa") == [0, 1, 2, 3]
    assert kmp_search("ababcabcabababd", "ababd") == [10]
    assert kmp_search("aaaaa", "aaa") == [0, 1, 2]  # overlapping
    assert kmp_search("hello world", "world") == [6]
    assert kmp_search("hello", "xyz") == []
    assert kmp_search("abc", "abcd") == []
    assert kmp_search("abc", "") == []
    print("all tests passed")
