# Day 30: Greedy Interval Scheduling（贪心区间调度）

## 题目
给定一组活动，每个活动有开始和结束时间 `(start, end)`，选出尽可能多的互不重叠活动。

## 做法
贪心策略：先按结束时间从早到晚排序，然后依次考察每个活动——只要它的开始时间不早于上一个已选活动的结束时间，就选它。每次选最早结束的活动，能给后面留出最多空间，因此得到的是最优解。时间复杂度 O(n log n)（排序占主导）。

## 运行
```bash
python3 day-30/interval_scheduling.py
```
脚本内含 assert 自测，全部通过时打印 `interval_scheduling: all tests passed`。
