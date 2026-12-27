"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        #Interval given as object, stated above.
        #Sort all intervals first by start time, easy to detect overlaps
        intervals.sort(key = lambda i : i.start)
        #Loops over each interval starting at the first one, checking each one
        for i in range(1, len(intervals)):
            i1 = intervals[i - 1]
            i2 = intervals[i]
            #If the end of 2nd interval starting point is less than the end of the 1st interval, return false
            if i1.end > i2.start:
                return False
        return True