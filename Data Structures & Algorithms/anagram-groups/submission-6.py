class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        def process(word):
            total = [0]*26
            for ch in word:
                total[ord(ch)-ord('a')]+=1
            return total
        ans = defaultdict(list)
        for word in strs:
            res = process(word)
            ans[tuple(res)].append(word)
        return list(ans.values())