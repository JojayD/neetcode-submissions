import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        
        heapq.heapify_max(stones)
        print("Heap queue:", stones)
        
        while len(stones) >= 2:
            a, b = heapq.heappop_max(stones), heapq.heappop_max(stones)
            if abs(a - b) > 0:
                
                heapq.heappush_max(stones, abs(a - b))
            elif a-b==0:
                heapq.heappush(stones,0)
            print(stones)
        return stones[0]
