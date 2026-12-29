class KthLargest:

    def __init__(self, k: int, nums: List[int]):
        self.k = k
        self.nums=nums
        heapq.heapify(nums)
        print(nums)
    
    def add(self, val: int) -> int:
        if not self.nums:
            return self.nums[0]
        print(self.nums)
        heapq.heappush(self.nums,val)

        while len(self.nums) > self.k:
            heapq.heappop(self.nums)
        print(self.nums[0])
        return self.nums[0]



