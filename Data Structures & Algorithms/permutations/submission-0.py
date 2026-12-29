class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        #Im thinking that the only difference between this is that we can reuse numbers so instead of completely getting rid of the number we can actually so we dont have to use start we can start from the beginning every time to get all possible combinations
        res,path = [],[]
        def backtrack():
            if len(path) == len(nums):
                res.append(path.copy())
            if len(path) > len(nums):
                return

            for i in range(len(nums)):
                
                if nums[i] in path:
                    continue
                path.append(nums[i])
                backtrack()
                path.pop()
        
        backtrack()
        return res
