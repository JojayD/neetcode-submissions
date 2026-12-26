class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        freq=Counter(tasks)
        q=deque()
        h = []
        
        for v in freq.values():
            heapq.heappush_max(h,v)
        time=0

        while q or h:
            time+=1
            if h:
                c = heapq.heappop_max(h)
                if c > 1:
                    q.append((c,time+n))
            if q and q[0][1] == time:
                c,t =q.popleft()
                heapq.heappush_max(h,c-1)
        return time
