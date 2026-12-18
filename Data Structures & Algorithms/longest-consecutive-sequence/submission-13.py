class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        sset = set(nums)
        longest = 1
        seq = 1
        for i in nums:
            if i - 1 in sset:
                continue
            j = i + 1
            while j in sset:
                sset.remove(j)
                j+=1
            longest = max(longest,j-i)
        return longest
            
