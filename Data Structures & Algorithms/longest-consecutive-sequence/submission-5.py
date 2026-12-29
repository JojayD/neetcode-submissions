class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if not nums:
            return 0
        biggest=1
        s=set(nums)
        for r in range(len(s)):
            if nums[r]-1 not in nums:
                curr = nums[r]
                curr_amt = 1
                while curr + 1 in nums:
                    s.add(curr)
                    curr +=1
                    curr_amt +=1
                    biggest = max(curr_amt,biggest)
                s.clear()
        
        return biggest

                
