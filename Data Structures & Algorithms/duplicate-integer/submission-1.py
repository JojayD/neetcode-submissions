class Solution:
    def hasDuplicate(self, nums: List[int]) -> bool:
        dupe = set()

        for el in nums:
            if el in dupe:
                return True
            else:
                dupe.add(el)

        return False