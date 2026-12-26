class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        
        """
        use heap in order to keep track of largest numbers amount
        """
        h = []
        c = Counter(nums)
        res = []
        for key,value in c.items():
            heapq.heappush(h,[-value, key])

        while k > 0:
            n = heapq.heappop(h)
            res.append(n[1])
            k-= 1
        return res
            
        
            
         
        


        
        
        
