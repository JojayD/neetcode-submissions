import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        
        heapq.heapify_max(stones)
        print("Heap queue:", stones)
        
        while len(stones) >= 2:
            a, b = heapq.heappop_max(stones), heapq.heappop_max(stones)
            if a - b > 0:
                print(a - b)
                heapq.heappush_max(stones, a - b)
            else:
                continue
        return stones[0]
