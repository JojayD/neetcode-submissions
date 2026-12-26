class Solution:
    def maxProfit(self, prices: List[int]) -> int:
        profit=0
        l,r = 0,1
        while r<len(prices):
            cur_prof = prices[r]-prices[l]
            profit=max(cur_prof,profit)
            if prices[l] > prices[r]:
                l=r
            r+=1
        return profit