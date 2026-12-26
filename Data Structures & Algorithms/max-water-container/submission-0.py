class Solution:
    def maxArea(self, heights: List[int]) -> int:
        max_amt = 0

        l,r = 0, len(heights) - 1

        while l < r:
            """
            What we want to be careful is the heights, logically the container can only hold up to the lowest 
            of the two pointers
            """
            cur_amt = abs(l-r) * min(heights[l],heights[r])
            max_amt = max(cur_amt, max_amt)

            if heights[l] > heights[r]:
                r-=1
            else:
                l+=1
        return max_amt