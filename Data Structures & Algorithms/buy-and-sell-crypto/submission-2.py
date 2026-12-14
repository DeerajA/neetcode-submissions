class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        if len(prices) <= 1:
            return 0
        highest = []
        most = 0
        for i in range(len(prices)-1):
            most = prices[i+1] - min(prices[0:i+1])
            highest.append(max(0,most))
        return max(highest)
