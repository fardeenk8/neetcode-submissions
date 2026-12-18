class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[0])      #Sort the intervals in ascending order on the starting element..
        result = [intervals[0]] #Initialize a result array
        for start,end in intervals:   #Iterate through every interval..
            lastEnd = result[-1][1]
            if start > lastEnd:    #Check if the result is not empty or if the first digit of current interval is greater than the second digit of result interval.
                result.append([start,end])  #Append to result
            else:
                result[-1][1] = max(lastEnd, end)  #Else calculate max between second digit of current and result. 
        return result 

        