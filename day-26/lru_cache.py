"""Day 26: LRU cache (least recently used).

Implement a fixed-capacity cache with O(1) get/put using
collections.OrderedDict: move accessed keys to the end (most
recent), and evict from the front (least recent) when full.
"""
from collections import OrderedDict


class LRUCache:
    def __init__(self, capacity: int):
        if capacity <= 0:
            raise ValueError("capacity must be positive")
        self.capacity = capacity
        self._data: OrderedDict = OrderedDict()

    def get(self, key, default=None):
        if key not in self._data:
            return default
        self._data.move_to_end(key)
        return self._data[key]

    def put(self, key, value) -> None:
        if key in self._data:
            self._data.move_to_end(key)
        self._data[key] = value
        if len(self._data) > self.capacity:
            self._data.popitem(last=False)  # evict least recently used

    def __len__(self) -> int:
        return len(self._data)

    def __contains__(self, key) -> bool:
        return key in self._data


if __name__ == "__main__":
    cache = LRUCache(2)
    cache.put("a", 1)
    cache.put("b", 2)
    assert cache.get("a") == 1          # a becomes most recent
    cache.put("c", 3)                   # evicts b (least recent)
    assert cache.get("b") is None
    assert cache.get("c") == 3
    cache.put("c", 30)                  # update existing key
    assert cache.get("c") == 30
    assert len(cache) == 2
    assert "a" in cache and "b" not in cache
    print("all tests passed")
