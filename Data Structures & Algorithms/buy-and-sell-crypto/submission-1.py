class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        # Can you ever have a negative stock balance?
        # The constraints seem pretty low
        l = 0
        profit = 0
        for r,num in enumerate(prices):
            cur_profit = num - prices[l]
            profit=max(profit,cur_profit)
            if prices[l] >= prices[r]:
                l = r
        return profit
             
