class Solution:
    def subsetsWithDup(self, nums: List[int]) -> List[List[int]]:
        
        #what im thinking here is that with duplicates means we can backtrack without worry about skipping numbers
        #only difference i would think there would be is that we can append an empty array and also we can 
        
        res,path=[],[]
        nums.sort()
        def backtrack(start):
            if len(path) > len(nums):
                return
            
            res.append(path.copy())
            
            
            for i in range(start,len(nums)):
                if i > start and nums[i-1] == nums[i]:
                    continue
                path.append(nums[i])
                backtrack(i+1)
                path.pop()
            
        backtrack(0)
        return res
