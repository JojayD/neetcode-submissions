class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        #Goal is to have the 3 numbers add up to zero
        #Edge cases are triples that are the same for example we have
        # [-1,0,1], [1,-1,0]
        # what happens when there is the same number twice I would think to skip it

        #use this as a pointer
        nums = sorted(nums)
        ans = []
        for idx,num in enumerate(nums):
            #so if the number is positive we can skip im also thinking if the number is the same number as before we can skip but we do that in another loop
            l,r = idx+1, len(nums)-1
            if idx > 0 and nums[idx - 1] == num:
                continue
            if num > 0:
                continue
            
            while l < r:
                cur_add = nums[l] + nums[r] + num 
                if cur_add == 0:
                    ans.append([nums[l],nums[r],num])
                if cur_add > 0:
                    r-=1
                else:
                    l+=1
                    while nums[l-1] == nums[l] and l < r:
                        l+=1
                
        return ans
                    


