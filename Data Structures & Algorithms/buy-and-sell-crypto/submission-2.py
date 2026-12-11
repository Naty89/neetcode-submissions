class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) < 1:
            return 0
        
        low = prices[0]
        best = 0
        for p in prices:
            low = min(low, p)
            best = max(best, p - low)

        return best