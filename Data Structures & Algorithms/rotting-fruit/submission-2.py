class Solution:
    def orangesRotting(self, grid: List[List[int]]) -> int:
        # rows, cols = len(grid), len(grid[0])
        # minutes = 0
        # fresh = 0
        # queue = deque()

        # for r in range(rows):
        #     for c in range(cols):
        #         if grid[r][c] == 2:
        #             queue.append((r,c)) 
        #         elif grid[r][c] == 1:
        #             fresh += 1

        # directions = [[-1,0], [1,0], [0,-1],[0,1]]

        # while queue and fresh > 0:
        #     size = len(queue)

        #     for _ in range(size):
        #         row, col = queue.popleft()
                
        #         for dr, dc in directions:
        #             r, c = row + dr, col + dc
        #             if 0 <= r < rows and 0 <= c < cols and grid[r][c] == 1:
        #                 grid[r][c] = 2
        #                 fresh -= 1
        #                 queue.append((r,c))
        #     minutes += 1
        
        # if fresh > 0:
        #     return -1

        # return minutes   

        rows, cols = len(grid), len(grid[0])
        fresh = 0
        minutes = 0

        queue = deque()

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == 2:
                    queue.append((r,c))
                elif grid[r][c] == 1:
                    fresh += 1

        while queue and fresh > 0:
            size = len(queue)
            directions = [[1,0], [-1,0], [0,1], [0,-1]]

            for _ in range(size):
                row, col = queue.popleft()
                
                for dr, dc in directions:
                    r,c = row + dr, col + dc
                    if 0 <= r < rows and 0 <= c < cols and grid[r][c] == 1:
                        grid[r][c] = 2
                        fresh -= 1
                        queue.append((r,c))
            minutes += 1

        if fresh > 0:
            return -1

        return minutes


