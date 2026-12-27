# Day 27: KMP 字符串匹配

## 做法

在文本中查找模式串的全部出现位置（含重叠出现），时间复杂度 O(n + m)。

核心是前缀函数（失配表）`pi`：`pi[i]` 表示 `pattern[:i+1]` 的最长相等真前缀与真后缀的长度。匹配时若当前字符失配，不把模式串从头重来，而是回退到 `pi[j-1]` 继续比较，因此文本指针永不回退。

- `prefix_function(pattern)`：构造失配表，本身也用同样的回退技巧，O(m)。
- `kmp_search(text, pattern)`：扫描文本，完整匹配后记录起始下标并回退到 `pi[j-1]`，从而支持重叠匹配（如在 `aaaaa` 中找 `aaa` 得到 `[0, 1, 2]`）。

## 运行方法

```bash
python3 day-27/kmp_search.py
```

输出 `all tests passed` 表示自测全部通过。
