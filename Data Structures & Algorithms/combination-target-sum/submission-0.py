class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        path,res = [],[]
        def backtrack(start):
            if sum(path)==target:
                res.append(path.copy())
            
            if sum(path) > target:
                return
            

            for i in range(start,len(nums)):
                path.append(nums[i])
                backtrack(i)
                path.pop()

        backtrack(0)
        return res