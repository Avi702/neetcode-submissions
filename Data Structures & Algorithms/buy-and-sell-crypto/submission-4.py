class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)
        L = 0
        maxProfit = 0
        for R in range(n):
            if prices[R] < prices[L]:
                L = R
            maxProfit = max(prices[R]-prices[L],maxProfit)
        return maxProfit