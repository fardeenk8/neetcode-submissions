"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:

        if not intervals:
            return 0

        events = []

        for interval in intervals:
            start = interval.start
            end = interval.end
            events.append((start, 1))
            events.append((end, -1))

        
        events.sort()

        active = 0
        maximum = 0

        for time, change in events:
            active += change
            maximum = max(active, maximum)

        return maximum
         

        
        