class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        length = len(prices)
        lowest = math.inf
        profit = 0
        for j in range(length):
            profit = max(profit, prices[j] - lowest)
            lowest = min(lowest, prices[j])
        if profit < 0:
            return 0
        return profit 

        