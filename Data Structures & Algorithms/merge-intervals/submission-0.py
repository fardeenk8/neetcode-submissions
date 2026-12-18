class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[0])
        result = []
        for current in intervals:
            if not result or current[0] > result[-1][1]:
                result.append(current)
            else:
                result[-1][1] = max(result[-1][1], current[1])
        return result 

        