class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        s={}
        for idx, el in enumerate(nums):
            diff = target-el
            if diff in s:
                return [s[diff],idx]
            s[el]=idx


        
