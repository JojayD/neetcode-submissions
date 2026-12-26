class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        ROWS,COLS = len(grid), len(grid[0])
        q=deque()
        visit = set()
        INF =(2**31)-1
        dirs = [[1,0],[-1,0], [0,1],[-0,-1]] 
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    q.append((r, c, 0))
        
        def bfs(i,j,depth):
            visit.add((i,j))
            while q:
                for _ in range(len(q)):
                    x,y, depth = q.popleft()
                    for dx,dy in dirs:
                        addX, addY = dx + x, dy + y
                        if 0 <= addX < ROWS and 0 <= addY < COLS and (i,j) in visit and grid[addX][addY] == INF:
                            visit.add((addX,addY,depth+1))
                            q.append((addX,addY,depth+1))

                            grid[addX][addY] = depth + 1

        for r in range(ROWS):
            for c in range(COLS):
                if (r,c) not in visit and grid[r][c] == 0:
                    bfs(r,c,0)
            
