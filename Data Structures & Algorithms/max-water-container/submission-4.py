class Solution:
    def maxArea(self, heights: List[int]) -> int:
        #return the max amt of water that can be stored
        # int 
        # w * h 
        l,r = 0, len(heights)-1
        max_res = 0
        while l < r:
            cur_res = (r-l) * min(heights[r],heights[l])
            max_res = max(max_res,cur_res)
            if heights[l] < heights[r]:
                l+=1
            else:
                r-=1
        return max_res

       
                
                