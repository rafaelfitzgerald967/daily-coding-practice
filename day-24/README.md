# Day 24: Topological Sort（拓扑排序）

用 Kahn 算法对有向无环图（DAG）做拓扑排序：反复取出入度为 0 的节点，
并把其邻居的入度减一。若最终取出的节点数少于总节点数，说明图中有环，
抛出 `ValueError`。适合处理带依赖关系的任务调度，例如课程先修顺序。

## 运行

```bash
python3 day-24/topological_sort.py
```

程序内含 `assert` 自测：验证依赖顺序、空图、单节点、链式依赖，
以及有环时正确报错。
