class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """So I think the naïve way to think about it is you can essentially just count every character and then at the end of the day just whatever is the highest value you can see which one of those is the most frequent and then sort it out"""

        count = Counter(nums)
        h = []
        ans = []

        #first we want to push everything in the array by using the min heap

        for key,value in count.items():
            heapq.heappush(h,(value,key))
        print(len(h))
        while len(h) > k:
            heapq.heappop(h)
        print(h)
        for i in range(k):
            v = heapq.heappop(h)
            ans.append(v[1])
        return ans


        
       


        