class Solution:
    def combinationSum(self, nums: List[int], target: int) -> List[List[int]]:
        
        res = []
        path=[]
        
        
        def backtrack(start,added):
            if target == added:
                res.append(path.copy())
                return 

            if added>target:
                return
            for i in range(start,len(nums)):
                path.append(nums[i])
                added += nums[i]
                backtrack(i,added)
                path.pop()
                added -= nums[i]
        
        backtrack(0,0)
        return res

                