class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        res = [1]*len(nums)
        
        #Here we are going to do a sweep from right to left
        #starting with the prefix

        prefix=1

        for i in range(len(nums)):
            #this holds everything from the left
            res[i] = prefix
            prefix*=nums[i]
        postfix=1
        for i in range(len(nums)-1,-1,-1):
            res[i] *= postfix
            postfix *= nums[i]

        return res