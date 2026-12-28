# Day 28: 滑动窗口（Sliding Window）

## 主题

滑动窗口是一种双指针技巧：用 `left`、`right` 维护一个连续区间，右端不断扩张，左端只在必要时右移，从而把朴素的 O(n²) 枚举子串/子数组优化到 O(n)。

本练习包含两个例子：

1. **无重复字符的最长子串** `longest_unique_substring(s)`：用字典记录每个字符上次出现的位置；当重复字符落在当前窗口内时，把 `left` 跳到其上次位置之后。时间复杂度 O(n)，空间复杂度 O(min(n, 字符集大小))。
2. **定长窗口最大和** `max_window_sum(nums, k)`：先求前 k 个元素之和，之后每滑动一步只需加上新进入的元素、减去离开的元素。时间复杂度 O(n)，空间复杂度 O(1)。

## 运行方法

```bash
python3 day-28/sliding_window.py
```

程序内置 `assert` 自测，全部通过时输出 `All tests passed.`。
