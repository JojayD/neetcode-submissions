class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l,r = 1, max(piles)

        speedTotal = 0
        res = r
        
        while l<=r:
            k = (l+r)//2
            speedTotal = 0
            for p in piles:
                speedTotal += math.ceil(float(p)/k)
            
            if speedTotal <= h:
                res = k
                r = k - 1
            else:
                l = k + 1
        return res

