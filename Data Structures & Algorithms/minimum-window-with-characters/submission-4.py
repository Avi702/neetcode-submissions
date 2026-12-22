class Solution:
    from collections import Counter, defaultdict
    def minWindow(self, s: str, t: str) -> str:
        n = len(s)
        ct = Counter(t)
        need = len(ct.values())
        have = 0
        h = defaultdict(int)
        minlen = float('inf')
        start = -1
        L = 0
        for R in range(n):
            if s[R] in ct:
                h[s[R]]+=1
                if h[s[R]] == ct[s[R]]:
                    have += 1
            while have == need:
                if minlen > R - L + 1:
                    minlen = R - L + 1
                    start = L
                h[s[L]] -= 1
                if s[L] in ct and h[s[L]] < ct[s[L]]:
                    have -= 1
                L += 1
        return "" if start == -1 else s[start:start+minlen]
        