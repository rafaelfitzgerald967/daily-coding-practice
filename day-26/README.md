# Day 26: LRU cache

## 做法
用 `collections.OrderedDict` 实现固定容量的 LRU（最近最少使用）缓存：
- `get` 命中时把键移到末尾（标记为最近使用），未命中返回默认值；
- `put` 写入/更新后同样移到末尾，若超过容量则从头部淘汰最久未使用的键；
- `move_to_end` 与 `popitem(last=False)` 均为 O(1)，所以 `get`/`put` 都是 O(1)。

## 运行
```bash
python3 day-26/lru_cache.py
```
输出 `all tests passed` 表示自测通过。
