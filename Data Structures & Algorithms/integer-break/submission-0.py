class Solution:
    def integerBreak(self, n: int) -> int:
        self.cache = {}
        def dfs(total):
            if total in self.cache:
                return self.cache[total]
            res = 0
            for i in range(total,0,-1):
                res = max(res,i*(total-i),i*dfs(total-i))
            self.cache[total] = res
            return res
        return dfs(n)