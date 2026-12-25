class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        length = len(prices)
        prefix = [0] * length
        prefix[0] = math.inf
        for i in range(1, length):
            prefix[i] = min(prefix[i - 1], prices[i - 1])
        
        profit = 0
        for j in range(length):
            profit = max(profit, prices[j] - prefix[j])
        if profit < 0:
            return 0
        return profit 

        