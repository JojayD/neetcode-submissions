class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        #basically what im thinking is that when need a dont need a queue of some sort to append the nodes in the graph and see 
        # how deep it goes
        
        #first step is that we want to put into a graph
        g = {i:[] for i in range(n)}
        visit = set()
        ans = 0
        for u,v in edges:
            g[u].append(v)
            g[v].append(u)
        
        #we have to see how deep the dfs goes

        def dfs(i):
            if i in visit:
                return
            visit.add(i)
            for nei in g[i]:
                dfs(nei)
                    

            return True

        for i in range(n):
             if i not in visit:
                dfs(i)
                ans += 1
        return ans
    