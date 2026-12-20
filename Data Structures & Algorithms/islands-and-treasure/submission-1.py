class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        # rows, cols = len(grid), len(grid[0])
        # INF = 2147483647

        # queue = deque()
        
        # for r in range(rows):
        #     for c in range(cols):
        #         if grid[r][c] == 0:
        #             queue.append((r,c))


        # while queue:
        #     row, col = queue.popleft()
        #     directions = [[-1,0], [1,0], [0,1], [0,-1]]

        #     for dr, dc in directions:
        #         r, c = row + dr, col + dc
        #         if 0 <= r < rows and 0 <= c < cols and grid[r][c] == INF:
        #             grid[r][c] = grid[row][col] + 1
        #             queue.append((r,c))


        rows, cols = len(grid), len(grid[0])
        INF = 2147483647

        queue = deque()

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 0:
                    queue.append((r,c))

        while queue:
            row, col = queue.popleft()
            directions = [[1,0], [-1,0], [0,1], [0,-1]]

            for dr,dc in directions:
                r,c = row + dr, col + dc
                if 0 <= r < rows and 0 <= c < cols and grid[r][c] == INF:
                    grid[r][c] = grid[row][col] + 1
                    queue.append((r,c))





        


        
        