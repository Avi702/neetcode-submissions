class TrieNode:
    def __init__(self):
        self.children = {}
        self.endWord = False
class WordDictionary:

    def __init__(self):
        self.root = TrieNode()
    def addWord(self, word: str) -> None:
        cur = self.root
        for ch in word:
            if ch not in cur.children:
                cur.children[ch] = TrieNode()
            cur = cur.children[ch]
        cur.endWord = True
    def search(self, word: str) -> bool:
        cur = self.root
        n = len(word)
        def dfs(root,i):
            if i == n:
                return root.endWord
            if word[i] in root.children:
                return dfs(root.children[word[i]],i+1)
            if word[i] == ".":
                for ch in root.children:
                    res = dfs(root.children[ch],i+1)
                    if res:
                        return True
            return False
        return dfs(cur,0)

        
