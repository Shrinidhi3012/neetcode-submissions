class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows,cols = len(grid),len(grid[0])
        directions = [[0,-1],[0,1],[1,0],[-1,0]]
        area = 0
        def bfs(r,c):
            q = deque()
            res = 1
            grid[r][c]=0
            q.append((r,c))
            while q:
                r,c = q.popleft()
                for dr,dc in directions:
                    nr,nc = dr+r,dc+c
                    if (min(nr,nc)<0 or nr>=rows or nc>=cols or grid[nr][nc]==0):
                        continue
                    grid[nr][nc]=0
                    res +=1
                    q.append((nr,nc))
            return res
        for r in range(rows):
            for c in range(cols):
                if grid[r][c]==1:
                    area = max(area,bfs(r,c))
        return area