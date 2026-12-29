import math
class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        #So for product of array except self its every number in the array but itself, but we can do o(n) time and space complexity, I will try the naive way first
        ans = [0]*len(nums)
        i = 0
        while i < len(nums):
            allsum = []
            for idx,el in enumerate(nums):
                if i == idx:
                    continue
                allsum.append(el)
            res = math.prod(allsum)
            ans[i]=res
            i+=1
        return ans