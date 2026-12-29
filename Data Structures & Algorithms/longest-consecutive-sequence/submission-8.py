class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        biggest=1
        s=set(nums)
        for r in range(len(s)):
            if nums[r]-1 not in nums:
                length = 1
                while nums[r] + length in nums:
                    length+=1
                biggest = max(length,biggest)
        
        return biggest

                
