class Solution:
    def leastInterval(self, tasks: List[str], n: int) -> int:
        # The idea is that the heap represents the most frequent tasks we currently have. We use this heap to keep track of the most frequent tasks. Regarding the queue, we use it to determine which tasks we can pop next based on time. Once there are no more items in either the heap or the queue, it means we have processed everything.

        freq=Counter(tasks)
        h=[v for v in freq.values()]
        heapq.heapify_max(h)
        q=deque()
        time = 0
        while h or q:
            time+=1

            if h:
                count=heapq.heappop_max(h)-1
                if count > 0:
                    q.append((count,time+n))
            
            if q and q[0][1] == time:
                c,t=q.popleft()
                heapq.heappush_max(h,c)
        
        return time





         