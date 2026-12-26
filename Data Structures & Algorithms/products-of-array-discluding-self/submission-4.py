class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:

        #brute force way
        #multiply each element by everything but itself and store it in the current index
        # run time o(n^2)
        
        #res where we store everything

        res = [1]*len(nums)

        #we use prefix to multiply everything to the left

        prefix = 1

        [1,1,2,8]

        for i in range(len(nums)):
            res[i] = prefix
            prefix *= nums[i]
        
        postfix = 1

        for i in range(len(nums)-1,-1,-1):
            res[i] *= postfix
            postfix *= nums[i]
        return res
      

        #then the postfix to pass again reversing to multiply everything on the rightside

    