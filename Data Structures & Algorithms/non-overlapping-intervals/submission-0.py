class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key=lambda x: x[1])
        prev_end = intervals[0][1]
        removals = 0

        for current in intervals[1:]:
            if current[0] < prev_end:
                # current.remove(intervals)
                removals += 1
            else:
                prev_end = current[1]

        return removals


        

        
        