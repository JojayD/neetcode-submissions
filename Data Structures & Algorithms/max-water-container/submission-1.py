class Solution:
    def maxArea(self, heights: List[int]) -> int:
        # Could there be a case where all heights is all zero?
        # My first thought is to do a two pointer approach where our limit will either be the bigger for the left or the right 
        #So basically which ever is bigger gets to keep its place while we move the other pointer, thats the boundary for whatever would spill out
        
        l,r= 0, len(heights) -1
        max_water = 0

        while l < r:
            cur_water = abs(l-r) * min(heights[l],heights[r])
            max_water = max(cur_water, max_water)
            if heights[l] < heights[r]:
                l+=1
            else:
                r-=1
        return max_water
            
    

