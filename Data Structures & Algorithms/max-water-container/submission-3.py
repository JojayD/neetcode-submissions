class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #goal is to maximize the container height without losing water 

        l,r = 0, len(heights)-1
        res = 0

        while l < r:
            cur_area = (r-l) * min(heights[l],heights[r])
            res = max(res,cur_area)
            if heights[r] > heights[l]:
                l+=1
            else:
                r-=1    
        return res

                
                