class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        n = len(nums)
        nums.sort()
        res = []
        for i in range(n):
            if i > 0 and nums[i] == nums[i-1]:
                continue
            L = i + 1
            R = n - 1
            target = -nums[i]
            while L < R:
                total = nums[L] + nums[R]
                if total == target:
                    res.append([nums[i],nums[L],nums[R]])
                    L += 1
                    R -= 1
                    while L < R and nums[L-1] == nums[L]:
                        L += 1
                    while L < R and nums[R+1] == nums[R]:
                        R -= 1
                elif total < target:
                    L += 1
                else:
                    R -= 1
        return res 

                    
