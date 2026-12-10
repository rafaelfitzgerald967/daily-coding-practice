# Day 10: 二叉搜索树 (Binary Search Tree)

实现一个最小的二叉搜索树（BST），包含插入、查找和中序遍历。

## 做法

- `Node`：每个节点存一个 `key`，以及 `left` / `right` 子节点。
- `BinarySearchTree.insert(key)`：从根节点开始比较，小的往左、大的往右，
  找到空位就插入；遇到重复的 key 直接忽略，不重复插入。
- `BinarySearchTree.contains(key)`：同样按大小比较一路向下找，找到返回
  `True`，走到空节点返回 `False`。
- `BinarySearchTree.inorder()`：递归做中序遍历（左子树 → 节点 → 右子树），
  BST 的中序遍历结果一定是升序排列的。

## 运行方法

```bash
python3 day-10/bst.py
```

输出应为自测全部通过，以及一段演示：

```
All BST self-tests passed.
inorder: [2, 3, 4, 5, 6, 7, 8]
contains 4: True
contains 9: False
```

## 自测内容

- 空树的中序遍历是 `[]`，查找返回 `False`。
- 插入 5、3、7、2、4、6、8 后，中序遍历为 `[2, 3, 4, 5, 6, 7, 8]`。
- 查找存在的 key（4、7）为 `True`，不存在的 key（9、1）为 `False`。
- 重复插入 5、3 不改变树的结构。
- 单节点树的插入与查找。
