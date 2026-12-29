import heapq
class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        
        heapq.heapify(stones)
        print("Heap queue:", stones)
        
        while len(stones)>2:
            a,b = heapq.heappop(stones), heapq.heappop(stones)
            if b-a > 0:
                heapq.heappush(stones,b-a)
            else:
                continue
        return stones[0]
            
