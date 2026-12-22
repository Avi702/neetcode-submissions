class Solution:
    from collections import defaultdict
    def characterReplacement(self, s: str, k: int) -> int:
        if not s:
            return 0
        h = defaultdict(int)
        n = len(s)
        maxlen = 0
        L = 0
        for R in range(n):
            h[s[R]] += 1
            while ((R - L + 1) - max(h.values())) > k:
                h[s[L]] -= 1
                L += 1
            maxlen = max(maxlen,R-L+1)
        return maxlen