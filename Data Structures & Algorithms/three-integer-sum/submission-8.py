class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        
        res = []
        print(nums)
        for idx,el in enumerate(nums):
            if el > 0:
                break
            if el == nums[idx-1] and idx > 0:
                continue
            
            l,r = idx+1, len(nums)-1

            while l < r:
                added = nums[l] + nums[r] + el
                if added == 0:
                    res.append([nums[l],nums[r],el])
                    r-=1
                if added < 0:
                    l+=1
                else:
                    r-=1
                    while l < r and nums[l]==nums[l+1]:
                        l+=1
                
        
        return res


