class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        s = set()

        for el in nums:
            if el not in s:
                s.add(el)
            else:
                return True
        return False