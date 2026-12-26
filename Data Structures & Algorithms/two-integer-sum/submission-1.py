class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        hash_map = {}


        {4:0,}

        for idx,el in enumerate(nums):
            diff = target - el
            if diff in hash_map:
                return [hash_map[diff], idx]
            hash_map[el] = idx
        