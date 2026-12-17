class Solution:
    def singleNumber(self, nums: List[int]) -> int:
        sset = set()
        for i in nums:
            if i not in sset:
                sset.add(i)
            else:
                sset.remove(i)
        return list(sset)[0]