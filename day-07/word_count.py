"""Day 7: 字典统计 (word frequency with dict).

统计一段文本中每个单词出现的次数，忽略大小写和标点。
"""


def word_count(text: str) -> dict:
    """返回单词到出现次数的字典，单词统一小写。"""
    counts: dict = {}
    word = []
    for ch in text:
        if ch.isalnum():
            word.append(ch.lower())
        elif word:
            key = "".join(word)
            counts[key] = counts.get(key, 0) + 1
            word = []
    if word:
        key = "".join(word)
        counts[key] = counts.get(key, 0) + 1
    return counts


def most_common(text: str, n: int = 3) -> list:
    """返回出现次数最多的前 n 个 (单词, 次数)，按次数降序、单词升序排列。"""
    counts = word_count(text)
    return sorted(counts.items(), key=lambda item: (-item[1], item[0]))[:n]


def main() -> None:
    sample = "Hello hello world! Hello, Python. Python is fun, fun, fun."
    print("词频：", word_count(sample))
    print("最常见：", most_common(sample, 3))


if __name__ == "__main__":
    # 自测
    assert word_count("") == {}
    assert word_count("a a b") == {"a": 2, "b": 1}
    assert word_count("Hello hello HELLO") == {"hello": 3}
    assert word_count("one, two; one.") == {"one": 2, "two": 1}
    assert word_count("123 123 abc") == {"123": 2, "abc": 1}
    assert most_common("a b a c a b", 2) == [("a", 3), ("b", 2)]
    assert most_common("x y z", 5) == [("x", 1), ("y", 1), ("z", 1)]
    assert most_common("", 3) == []
    print("所有自测通过")
    main()
