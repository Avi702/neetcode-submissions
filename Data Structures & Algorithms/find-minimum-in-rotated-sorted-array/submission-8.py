class Solution:
    def findMin(self, nums: List[int]) -> int:
        n = len(nums)
        L = 0
        R = n - 1
        minVal = float('inf')
        while L <= R:
            M = (L + R)//2
            minVal = min(nums[M],minVal)
            if nums[R] < nums[M]:
                L = M + 1
            else:
                R = M - 1

        return minVal



