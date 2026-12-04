class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort(key= lambda x: x[1])

        res = 0
        prev_end = intervals[0][1]
        for s, e in intervals[1:]:
            if prev_end > s: # over lap
                res += 1
            else:
                prev_end = e
        return res

