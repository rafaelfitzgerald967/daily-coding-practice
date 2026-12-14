"""Day 14: 哈希表 (Hash Table)

哈希表用哈希函数把键映射到数组下标，平均情况下查找、插入、
删除都是 O(1)。两个键映射到同一个下标时叫冲突，这里用拉链法
解决：每个下标挂一条链表，冲突的键值对都放在同一条链上，
查找时在链上逐个比对键。
"""

from __future__ import annotations


class HashTable:
    """用拉链法解决冲突的简单哈希表，只支持字符串键。"""

    def __init__(self, capacity: int = 8) -> None:
        if capacity < 1:
            raise ValueError("capacity 必须大于等于 1")
        self._buckets: list[list[list]] = [[] for _ in range(capacity)]
        self._size = 0

    def _index(self, key: str) -> int:
        """把键映射到桶下标：逐字符累加再取模，简单但确定。"""
        h = 0
        for ch in key:
            h = h * 31 + ord(ch)
        return h % len(self._buckets)

    def put(self, key: str, value) -> None:
        """插入或更新键值对；键已存在时更新它的值。"""
        bucket = self._buckets[self._index(key)]
        for pair in bucket:
            if pair[0] == key:
                pair[1] = value
                return
        bucket.append([key, value])
        self._size += 1

    def get(self, key: str, default=None):
        """返回键对应的值；键不存在时返回 default。"""
        bucket = self._buckets[self._index(key)]
        for k, v in bucket:
            if k == key:
                return v
        return default

    def remove(self, key: str) -> bool:
        """删除键，删掉返回 True，键不存在返回 False。"""
        bucket = self._buckets[self._index(key)]
        for i, pair in enumerate(bucket):
            if pair[0] == key:
                del bucket[i]
                self._size -= 1
                return True
        return False

    def __contains__(self, key: str) -> bool:
        bucket = self._buckets[self._index(key)]
        return any(k == key for k, _ in bucket)

    def __len__(self) -> int:
        return self._size


if __name__ == "__main__":
    # 少量 assert 自测
    table = HashTable()
    assert len(table) == 0
    assert table.get("missing") is None
    assert table.get("missing", "default") == "default"
    assert "a" not in table
    assert table.remove("a") is False

    table.put("apple", 1)
    table.put("banana", 2)
    table.put("cherry", 3)
    assert len(table) == 3
    assert table.get("apple") == 1
    assert table.get("banana") == 2
    assert table.get("cherry") == 3
    assert "banana" in table

    # 更新已有键：值变了，长度不变
    table.put("apple", 10)
    assert table.get("apple") == 10
    assert len(table) == 3

    # 删除：删掉的查不到，其他键不受影响
    assert table.remove("banana") is True
    assert table.get("banana") is None
    assert "banana" not in table
    assert len(table) == 2
    assert table.remove("banana") is False

    # 小容量故意制造冲突，拉链法应仍然正确
    small = HashTable(capacity=2)
    for i in range(10):
        small.put(f"key{i}", i)
    assert len(small) == 10
    for i in range(10):
        assert small.get(f"key{i}") == i
    print("自测全部通过")

    demo = HashTable()
    demo.put("name", "Monica")
    demo.put("day", 14)
    print(f"name = {demo.get('name')}，day = {demo.get('day')}，共 {len(demo)} 个键")
