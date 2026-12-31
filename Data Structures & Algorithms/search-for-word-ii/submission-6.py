class TrieNode:
    def __init__(self):
        self.children = {}
        self.endWord = False
class Trie:
    def __init__(self):
        self.root = TrieNode()
    def addWord(self, word):
        cur = self.root
        for ch in word:
            if ch not in cur.children:
                cur.children[ch] = TrieNode()
            cur = cur.children[ch]
        cur.endWord = True
class Solution:
    def findWords(self, board: List[List[str]], words: List[str]) -> List[str]:
        trie = Trie()
        for word in words:
            trie.addWord(word)
        visit = set()
        m = len(board)
        n = len(board[0])
        self.res = []
        def dfs(r,c,word,node):
            if r >= m or c >= n or (r,c) in visit or r < 0 or c < 0 or board[r][c] not in node.children:
                return
            word.append(board[r][c])
            temp = node.children[board[r][c]]
            if temp.endWord:
                self.res.append("".join(word))
                temp.endWord = False
            visit.add((r,c))
            dfs(r+1,c,word,temp)
            dfs(r-1,c,word,temp)
            dfs(r,c+1,word,temp)
            dfs(r,c-1,word,temp)
            word.pop()
            visit.remove((r,c))
        for r in range(m):
            for c in range(n):
                if board[r][c] in trie.root.children:
                    dfs(r,c,[],trie.root)
        return self.res












