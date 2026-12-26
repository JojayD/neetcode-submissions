class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        h = []
        heapq.heapify_max(h)


        for x,y in points:
            dist = math.sqrt((x-0)**2 + (y-0)**2)
            heapq.heappush_max(h,(dist,[x,y]))
            while len(h) > k:
                heapq.heappop_max(h)
        
        points = [point for _, point in h]
        return points 