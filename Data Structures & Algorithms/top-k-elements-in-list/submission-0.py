class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        dic = {}
        heap = []
        ans = []
        #from the heap we are going to have to pop the top ones
        for el in nums:
            dic[el] = dic.get(el, 0) + 1
        
        for key,value in dic.items():
            heapq.heappush(heap,(-value,key))
        
        while k > 0:
            val = heapq.heappop(heap)
            print(val)
            ans.append(val[1])
            k-=1
        return ans