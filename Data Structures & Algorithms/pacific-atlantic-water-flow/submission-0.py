class Solution:
    def pacificAtlantic(self, heights: List[List[int]]) -> List[List[int]]:
        m, n = len(heights), len(heights[0])
        pacific = set()
        atlantic = set()

        directions = [[1,0],[-1,0],[0,-1],[0,1]]

        def dfs(r,c,visited):
             #Mark visited
            visited.add((r,c))

            #Explore all four directions
            for dr, dc in directions:
                nr, nc = r + dr, c + dc
            #Check boundaries of the matrix
                if nr < 0 or nr >= m or nc < 0 or nc >= n:
                    continue 

            #Check if already visited 
                if (nr,nc) in visited:
                    continue 

            #Check reverse water flow condition
                if heights[nr][nc] < heights[r][c]:
                    continue
            
                dfs(nr,nc, visited)

        #Pacific
        for c in range(n):
            dfs(0,c, pacific)

        for r in range(m):
            dfs(r,0,pacific)

        #Atlantic
        for c in range(n):
            dfs(m-1, c, atlantic)

        for r in range(m):
            dfs(r, n-1, atlantic)

        result = []

        for r in range(m):
            for c in range(n):
                if (r,c) in pacific and (r,c) in atlantic:
                    result.append((r,c))

        return result




        