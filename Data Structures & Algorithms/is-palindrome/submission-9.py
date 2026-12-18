class Solution:
    def isPalindrome(self, s: str) -> bool:
        sset= set("qwertyuiopasdfghjklzxcvbnm")
        n = len(s)
        l = 0
        r = n - 1
        while l <= r:
            while l < r and s[l].lower() not in sset and not s[l].isdigit():
                l += 1
            while l < r and s[r].lower() not in sset and not s[r].isdigit():
                r -= 1
            if s[l].lower() != s[r].lower():
                return False
            r -= 1
            l += 1
        return True