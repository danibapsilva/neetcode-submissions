class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        n = len(prices)

        maxP = l = 0
        for r in range(n):
            if prices[r] < prices[l]:
                l = r
            else:
                maxP = max(maxP, prices[r] - prices[l])
        return maxP