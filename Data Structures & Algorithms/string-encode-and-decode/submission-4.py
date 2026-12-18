class Solution:
    def encode(self, strs: List[str]) -> str:
        res = []
        for word in strs:
            res.append(str(len(word))+"_"+word)
        return "".join(res)
    def decode(self, s: str) -> List[str]:
        res = []
        n = len(s)
        i = 0; j = 0
        while i < n:
            if s[i] == "_":
                length = int(s[j:i])
                res.append(s[i+1:i+length+1])
                i = i + length + 1
                j = i
            else:
                i+=1
        return res
