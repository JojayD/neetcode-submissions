class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        #essentially our goal is to traverse through each tresure chest 
        # so what we are essentially going to do is just traverse the array 
        # question how will we measure the distance? my thought is that we measure it by just doing the bfs
        # and keep on addin to the bfs

        ROWS,COLS = len(grid), len(grid[0])
        INF = (2**31)-1
        visited = set()
        q = deque()
        directions = [[1,0],[-1,0],[0,1],[0,-1]]

        #find the 0s first

        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == 0:
                    q.append((r, c, 0))

        def bfs(i,j,depth):
            visited.add((i,j))
            while q:
                for _ in range(len(q)):
                    x,y,depth = q.popleft()
                    for dx,dy in directions:
                        addedX, addedY = dx+x, dy+y 
                        if 0 <= addedX < ROWS and 0 <= addedY < COLS and grid[addedX][addedY] == INF and (addedX,addedY) not in visited:
                            q.append((addedX, addedY, depth+1))
                            visited.add((addedX,addedY))
                            grid[addedX][addedY] = depth+1

        for r in range(ROWS):
            for c in range(COLS):
                if (r,c) not in visited and grid[r][c] == 0:
                    bfs(r,c,0)
        



