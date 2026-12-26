class Solution:
    def twoSum(self, numbers: List[int], target: int) -> List[int]:
        #SInce we know that the array is sorted im thinking we can just use two pointer or something to check if the sum is smaller, alternatively we can figure out if something as well we can binary search to figure out if th

        #first lets set up binary search

        l,r = 0, len(numbers)-1
        while l < r:
            mid = (l+r) // 2
            add = numbers[r] + numbers[l]
            if add == target:
                return [l+1,r+1]
            if add > target:
                r-=1
            else:
                l+=1
            

                