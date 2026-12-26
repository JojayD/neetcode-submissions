class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        visited= set()
        graph = {i:[] for i in range(n)}
        if len(edges) > (n - 1):
            return False

        for u,v in edges:
            graph[u].append(v)
            graph[v].append(u)


        def dfs(node, parent):
        # If this node was already visited (and it's not our parent), we found a cycle
            if node in visited:
                return False
            
        # Mark current node as visited
            visited.add(node)
    # Explore all neighbors
            for neighbor in graph[node]:
                if neighbor == parent:
                    continue
                if not dfs(neighbor,node):
                    return False
            return True

        return dfs(0,-1) and len(visited) == n
            

