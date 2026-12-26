class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        """
        First we need to sort the array
        Why?: We know that when sorting the array we dont want to have the pointer land on a pos number bc once it gets 
        past that you are just going to add pos numbers and it will never be zero so essentially what we can do is skip this part.
        """

        nums.sort()
        res = []
        for idx,el in enumerate(nums):
            if idx>0 and nums[idx] == nums[idx-1]:
                continue
            if el > 0:
                break
            l, r = idx + 1, len(nums)-1
            while l < r:
                threeSum = nums[l] + nums[r] + el
                if threeSum > 0:
                    r -= 1
                elif threeSum < 0:
                    l+=1
                else:
                    res.append([nums[l],nums[r], el])
                    l += 1  # Move forward first
                    r -= 1  # Move backward first
        
                       
                    while nums[l] == nums[l-1] and l < r:
                        l+=1

                            
                            
        return res
                
        