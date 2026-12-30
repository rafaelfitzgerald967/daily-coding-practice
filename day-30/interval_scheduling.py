"""Day 30: greedy interval scheduling.

Given activities with (start, end) times, select the maximum number of
non-overlapping activities. The greedy choice is to always take the
activity that finishes earliest among those that can still be taken.
"""


def max_activities(intervals):
    """Return a maximum-size list of non-overlapping (start, end) intervals."""
    chosen = []
    last_end = None
    for start, end in sorted(intervals, key=lambda iv: (iv[1], iv[0])):
        if last_end is None or start >= last_end:
            chosen.append((start, end))
            last_end = end
    return chosen


if __name__ == "__main__":
    assert max_activities([]) == []
    assert max_activities([(1, 3)]) == [(1, 3)]
    # Classic example: pick (1,2), (3,4), (5,7), (8,9) -> 4 activities.
    sample = [(1, 4), (3, 5), (0, 6), (5, 7), (3, 9), (5, 9), (6, 10),
              (8, 11), (8, 12), (2, 14), (12, 16), (1, 2), (3, 4), (8, 9)]
    result = max_activities(sample)
    assert result == [(1, 2), (3, 4), (5, 7), (8, 9), (12, 16)], result
    # Back-to-back activities (end == next start) do not overlap.
    assert max_activities([(0, 1), (1, 2), (2, 3)]) == [(0, 1), (1, 2), (2, 3)]
    # Fully overlapping: only the earliest-finishing one is taken.
    assert max_activities([(0, 10), (1, 2), (0, 5)]) == [(1, 2)]
    print("interval_scheduling: all tests passed")
    print("sample selection:", result)
