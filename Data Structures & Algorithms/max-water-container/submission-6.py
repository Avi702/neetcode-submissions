class Solution:
    def maxArea(self, heights: List[int]) -> int:
        n = len(heights)
        L = 0
        R = n - 1
        maxWater = 0
        while L <= R:
            height = min(heights[L],heights[R])
            width = R - L
            water = height*width
            maxWater = max(maxWater,water)
            if heights[L] < heights[R]:
                
                L += 1
            else:
                R -= 1
        return maxWater
            
