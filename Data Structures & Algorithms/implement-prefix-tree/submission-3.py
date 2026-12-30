class TrieNode:
    def __init__(self, letter = ""):
        self.letter = letter
        self.endWord = False
        self.children = {}
class PrefixTree:

    def __init__(self):
        self.root = TrieNode()
    def insert(self, word: str) -> None:
        cur = self.root
        for i in word:
            if i not in cur.children:
                cur.children[i] = TrieNode(i)
            cur = cur.children[i]
        cur.endWord = True
    def search(self, word: str) -> bool:
        cur = self.root
        for i in word:
            if i not in cur.children:
                return False
            cur = cur.children[i]
        return cur.endWord
    def startsWith(self, prefix: str) -> bool:
        cur = self.root
        for i in prefix:
            if i not in cur.children:
                return False
            cur = cur.children[i]
        return True
        