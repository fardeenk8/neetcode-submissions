class Solution:
    def searchMatrix(self, matrix: List[List[int]], target: int) -> bool:
        if not matrix or not matrix[0]:
            return False

        m = len(matrix)
        n = len(matrix[0]) 
        l = 0
        h = m * n - 1

        while l <= h:
            mid = (l + h) // 2
            row = mid // n
            col = mid % n
            val = matrix[row][col]

            if val > target:
                h = mid - 1
            elif val < target:
                l = mid + 1
            else:
                return True
        return False
        