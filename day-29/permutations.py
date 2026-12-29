"""Day 29: backtracking permutations.

Generate all permutations of a list of distinct elements using
backtracking: choose one unused element, recurse, then undo the
choice (backtrack) and try the next candidate.
"""

from typing import List, TypeVar

T = TypeVar("T")


def permutations(items: List[T]) -> List[List[T]]:
    """Return all permutations of *items* (assumed distinct)."""
    result: List[List[T]] = []
    current: List[T] = []
    used = [False] * len(items)

    def backtrack() -> None:
        if len(current) == len(items):
            result.append(list(current))
            return
        for i, item in enumerate(items):
            if used[i]:
                continue
            used[i] = True
            current.append(item)
            backtrack()
            current.pop()
            used[i] = False

    backtrack()
    return result


def main() -> None:
    assert permutations([]) == [[]]
    assert permutations([1]) == [[1]]
    assert permutations([1, 2]) == [[1, 2], [2, 1]]
    perms = permutations([1, 2, 3])
    assert len(perms) == 6
    assert [1, 2, 3] in perms and [3, 2, 1] in perms
    assert len({tuple(p) for p in perms}) == 6  # all distinct
    assert permutations(["a", "b", "c"])[0] == ["a", "b", "c"]
    print("permutations of [1, 2, 3]:", perms)
    print("All tests passed.")


if __name__ == "__main__":
    main()
