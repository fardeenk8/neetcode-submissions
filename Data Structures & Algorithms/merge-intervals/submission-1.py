class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x: x[0])      #Sort the intervals in ascending order on the starting element..
        result = [intervals[0]] #Initialize a result array
        for current in intervals:   #Iterate through every interval..
            if current[0] > result[-1][1]:    #Check if the result is not empty or if the first digit of current interval is greater than the second digit of result interval.
                result.append(current)  #Append to result
            else:
                result[-1][1] = max(result[-1][1], current[1])  #Else calculate max between second digit of current and result. 
        return result 

        