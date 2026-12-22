class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if not s:
            return 0
        seen = set()
        n = len(s)
        maxlen = 1
        L = 0
        for R in range(n):
            while L < R and s[R] in seen:
                seen.remove(s[L])
                L += 1
            seen.add(s[R])
            maxlen = max(maxlen,R-L+1)
        return maxlen
