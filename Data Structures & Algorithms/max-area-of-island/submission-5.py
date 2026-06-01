class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows,cols = len(grid),len(grid[0])
        directions = [[0,-1],[0,1],[1,0],[-1,0]]
        area = 0
        def dfs(r,c):
            res = 1
            if (r<0 or c<0 or c>=cols or r>=rows or grid[r][c] == 0):
                return 0
            grid[r][c] = 0
            for dr,dc in directions:
                res += dfs(dr+r,dc+c)
            return res
        for r in range(rows):
            for c in range(cols):
                if grid[r][c]==1:
                    area = max(area,dfs(r,c))
        return area