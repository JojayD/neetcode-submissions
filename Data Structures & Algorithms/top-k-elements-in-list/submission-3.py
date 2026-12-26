class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        """So I think the naïve way to think about it is you can essentially just count every character and then at the end of the day just whatever is the highest value you can see which one of those is the most frequent and then sort it out"""

        count = Counter(nums)
        h = []
        ans = []
        for key,value in count.items():
            heapq.heappush(h,(-value,key))
        while k > 0:
            n = heapq.heappop(h)
            ans.append(n[1])
            k-=1
        
        return ans
        


        
       


        