"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if not intervals:
            return True
        prev = intervals[0]
        for el in intervals[1:]:            
            if prev.end > el.start:
                return False
        return True