class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        s = set(nums)
        longest_cur = 1
        for el in nums:
            if el - 1 not in s:
                cur_num = el
                cur_len = 0
                while cur_num in s:
                    cur_num += 1 
                    cur_len += 1
                longest_cur = max(longest_cur,cur_len)
        
        return longest_cur
                
                    
                