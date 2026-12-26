class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        h={}
        for idx, el in enumerate(nums):
            diff = target - el

            if diff in h:
                return [h[diff],idx]

            h[el]=idx
