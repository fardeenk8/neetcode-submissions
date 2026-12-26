class Solution:
    def largestRectangleArea(self, heights: List[int]) -> int:
        stack = []
        max_area = 0

        for i in range(len(heights)):
            while stack and heights[i] < heights[stack[-1]]:
                height = heights[stack.pop()]

                if not stack:
                    width = i
                else:
                    width = i - stack[-1] - 1
                area = height * width
                max_area = max(area, max_area)

            stack.append(i)

        while stack:
            height = heights[stack.pop()]

            if not stack:
                width = len(heights)
            else:
                width = len(heights) - stack[-1] - 1
            
            area = height * width
            max_area = max(area, max_area)
        return max_area
        