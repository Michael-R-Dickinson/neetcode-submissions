"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        intervals = sorted(intervals, key = lambda interval: interval.start)
        
        # check if we ever have an interval that STARTs before the previous one ENDS
        prev_end = float('-inf')
        for interval in intervals:
            if interval.start < prev_end:
                return False
            prev_end = interval.end

        return True