class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        res = []
        print(nums)
        for idx, el in enumerate(nums):
            if el > 0:
                break
            if idx > 0 and nums[idx] == nums[idx-1]:
                continue
            l, r = idx + 1, len(nums)-1
            while l < r:
                target_sum = el+nums[l]+nums[r]
                if target_sum==0:
                    res.append([el,nums[l],nums[r]])
                if target_sum > 0:
                    r-=1
                else:
                    l+=1
                    while l < r and nums[l] == nums[l-1]:
                        l+=1
        return res


