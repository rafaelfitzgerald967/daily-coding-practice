# Day 21: Graph Depth-First Search（图深度优先搜索）

用显式栈实现迭代版 DFS：从起点出发，沿一条路径尽量走深，走不通再回退。用 `visited` 集合避免重复访问和环导致的死循环；邻居逆序入栈，使访问顺序与邻接表列出的顺序一致。

同时提供 `has_path`，判断目标节点是否可达。

## 运行

```bash
python3 day-21/graph_dfs.py
```

输出 DFS 访问顺序，并运行内置 `assert` 自测。
