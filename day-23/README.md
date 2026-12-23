# Day 23: Union-Find（并查集）

## 做法

用并查集维护元素分组：每个元素有一个 `parent` 指针，根节点代表所在集合。

- `find(x)`：沿 parent 指针找到根，并做路径压缩，把沿途节点直接挂到根下，后续查找接近 O(1)。
- `union(a, b)`：找到两者的根后按秩（rank）合并，较矮的树挂到较高的树下，避免退化成链表；已在同一集合时返回 `False`。
- `connected(a, b)`：比较两者的根是否相同。
- `components` 记录当前连通分量个数，每次成功合并减一。

文件里附带 assert 自测，覆盖合并、连通判断、重复合并和分量计数。

## 运行方法

```bash
python3 day-23/union_find.py
```

全部断言通过时输出 `all tests passed`。
