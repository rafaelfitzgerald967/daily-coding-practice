"""Day 25: Trie (prefix tree) for word insertion and prefix search."""


class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end = False


class Trie:
    def __init__(self):
        self.root = TrieNode()

    def insert(self, word: str) -> None:
        node = self.root
        for ch in word:
            node = node.children.setdefault(ch, TrieNode())
        node.is_end = True

    def _find(self, prefix: str):
        node = self.root
        for ch in prefix:
            if ch not in node.children:
                return None
            node = node.children[ch]
        return node

    def search(self, word: str) -> bool:
        node = self._find(word)
        return node is not None and node.is_end

    def starts_with(self, prefix: str) -> bool:
        return self._find(prefix) is not None

    def words_with_prefix(self, prefix: str) -> list[str]:
        node = self._find(prefix)
        if node is None:
            return []
        results = []

        def dfs(current, path):
            if current.is_end:
                results.append(path)
            for ch in sorted(current.children):
                dfs(current.children[ch], path + ch)

        dfs(node, prefix)
        return results


if __name__ == "__main__":
    trie = Trie()
    for w in ["apple", "app", "application", "banana", "band"]:
        trie.insert(w)
    assert trie.search("apple")
    assert trie.search("app")
    assert not trie.search("appl")
    assert not trie.search("orange")
    assert trie.starts_with("appl")
    assert not trie.starts_with("bananas")
    assert trie.words_with_prefix("app") == ["app", "apple", "application"]
    assert trie.words_with_prefix("ban") == ["banana", "band"]
    assert trie.words_with_prefix("z") == []
    print("All tests passed.")
    print(trie.words_with_prefix("app"))
