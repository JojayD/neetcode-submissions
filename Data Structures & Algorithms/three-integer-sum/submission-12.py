class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        
        res = []
        print(nums)
        for idx,el in enumerate(nums):
            if el > 0:
                break
            if idx > 0 and el == nums[idx-1]:
                continue
            
            l,r = idx+1, len(nums)-1

            while l < r:
                added = nums[l] + nums[r] + el

                if added < 0:
                    l+=1
                elif added > 0:
                    r-=1
                else:
                    res.append([nums[l],nums[r],el])
                    l+=1
                    r-=1
                    while l < r and nums[l]==nums[l+1]:
                        l+=1
                    while l < r and nums[r]==nums[r-1]:
                        r-=1
              
                    
                
        
        return res


