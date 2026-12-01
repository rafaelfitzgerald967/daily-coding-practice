"""Day 1: 回文判断 (palindrome check).

判断一个字符串在忽略大小写和非字母数字字符后，
正读和反读是否相同。
"""


def is_palindrome(text: str) -> bool:
    """忽略大小写与标点、空格后，判断 text 是否为回文。"""
    cleaned = "".join(ch.lower() for ch in text if ch.isalnum())
    left, right = 0, len(cleaned) - 1
    while left < right:
        if cleaned[left] != cleaned[right]:
            return False
        left += 1
        right -= 1
    return True


def main() -> None:
    examples = [
        "racecar",
        "RaceCar",
        "A man, a plan, a canal: Panama",
        "No 'x' in Nixon",
        "hello",
        "12321",
    ]
    for example in examples:
        print(f"{example!r}: {is_palindrome(example)}")


if __name__ == "__main__":
    # 自测
    assert is_palindrome("racecar") is True
    assert is_palindrome("RaceCar") is True
    assert is_palindrome("A man, a plan, a canal: Panama") is True
    assert is_palindrome("No 'x' in Nixon") is True
    assert is_palindrome("hello") is False
    assert is_palindrome("12321") is True
    assert is_palindrome("12345") is False
    assert is_palindrome("") is True
    assert is_palindrome("a") is True
    print("所有自测通过")
    main()
