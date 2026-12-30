class Solution:
    def exist(self, board: List[List[str]], word: str) -> bool:
        m = len(board)
        n = len(board[0])

        visit = set()
        def dfs(r,c,i):
            if i == len(word):
                return True
            if r >= m or c >= n or r < 0 or c < 0 or (r,c) in visit or word[i] != board[r][c]:
                return False
            visit.add((r,c))
            up = dfs(r+1,c,i+1)
            down = dfs(r-1,c,i+1)
            right = dfs(r,c+1,i+1)
            left = dfs(r,c-1,i+1)
            visit.remove((r,c))
            return up or down or right or left
        for r in range(m):
            for c in range(n):
                if board[r][c] == word[0]:
                    if dfs(r,c,0):
                        return True
        return False
                    
        