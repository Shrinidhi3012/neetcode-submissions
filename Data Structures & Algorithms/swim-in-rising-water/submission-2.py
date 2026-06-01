class Solution:
    def swimInWater(self, grid: List[List[int]]) -> int:
        N = len(grid)
        directions = [[1,0],[-1,0],[0,1],[0,-1]]
        visit = set()
        visit.add((0,0))
        minheap = [[grid[0][0],0,0]]
        while minheap:
            t,r,c = heapq.heappop(minheap)
            if r == N-1 and c == N-1:
                return t
            for dr,dc in directions:
                nr,nc = dr+r,dc+c
                if (nr<0 or nc<0 or nr==N or nc==N or (nr,nc)in visit):
                    continue
                visit.add((nr,nc))
                heapq.heappush(minheap,[max(grid[nr][nc],t),nr,nc])
            