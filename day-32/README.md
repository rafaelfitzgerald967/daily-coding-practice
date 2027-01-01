# Day 32: prefix sum

前缀和：预处理 `prefix[i+1] = prefix[i] + nums[i]`，任意区间 `[left, right]` 的和用 `prefix[right+1] - prefix[left]` 在 O(1) 时间得到，预处理 O(n)。

## 运行

```bash
python3 day-32/prefix_sum.py
```
