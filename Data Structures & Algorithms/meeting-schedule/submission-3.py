"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""

class Solution:
    def canAttendMeetings(self, intervals: List[Interval]) -> bool:
        if not intervals: return True
        intervals.sort(key= lambda x: x.start)
        stack = [intervals[0]]
        for inter in intervals[1:]:
            s, e = inter.start, inter.end
            if stack[-1].end > s:
                return False
            else:
                stack.append(inter)
        return True