class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # the thing we want to do is use a window to specifically see where there would be the most profit
        
        max_profit = float('-inf')
        l = 0
        for r in range(len(prices)):
            max_profit = max(max_profit, prices[r]-prices[l])
            if prices[l] > prices[r]:
                l = r
        return max_profit