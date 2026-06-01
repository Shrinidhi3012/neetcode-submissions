class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        rows, cols = len(grid),len(grid[0])
        directions = [[1,0],[-1,0],[0,1],[0,-1]]
        area = 0
        def dfs(r,c):
            res = 1
            if (min(r,c)<0 or r>=rows or c>=cols or grid[r][c]==0):
                return 0
            grid[r][c] = 0
            for dr,dc in directions:
                res += dfs(r+dr,c+dc)
            return res
        for r in range(rows):
            for c in range(cols):
                if grid[r][c]==1:
                    area = max(area,dfs(r,c))
        return area