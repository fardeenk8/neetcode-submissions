class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        result = []
        i = 0
        n = len(intervals)

        #Phase 1: Add intervals before the new interval
        while i < n and intervals[i][1] < newInterval[0]:   #Check whether second digit of interval is less than the first digit of newInterval or not.
            result.append(intervals[i])     #If yes, then append the first interval since there is not overlapping
            i += 1
        
        #Phase 2: Merge all the overlapping intervals
        while i < n and intervals[i][0] <= newInterval[1]:      #Check whether the first digit of interval is less or equal to second digit of newInterval.
            #If yes then calculate the min and max for newintervals.
            newInterval[0] = min(intervals[i][0], newInterval[0])
            newInterval[1] = max(intervals[i][1], newInterval[1])
            i += 1

        #Phase 3: Add the merged interval and remaining intervals        
        result.append(newInterval)
        result.extend(intervals[i:])    #Creates a slice, which takes additional space complexity -> O(n)

        return result