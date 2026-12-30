class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        self.res = []
        n = len(nums)
        def dfs(i,ans,total):
            if total == target:
                self.res.append(ans[:])
                return
            for j in range(i,n):
                if total + nums[j] > target:
                    continue
                ans.append(nums[j])
                dfs(j,ans,total+nums[j])
                ans.pop()
        dfs(0,[],0)
        return self.res
