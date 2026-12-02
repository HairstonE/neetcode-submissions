class Solution:
    def eraseOverlapIntervals(self, intervals: List[List[int]]) -> int:
        intervals.sort()
        # print(intervals)
        count = 0
        i = 1
        while i < len(intervals):
            s1, e1 = intervals[i - 1]
            s2, e2 = intervals[i]

            if e1 > s2: # overlap
                if e1 > e2:
                    intervals.pop(i - 1)
                else:
                    intervals.pop(i)
                count += 1
            else:
                i += 1
        return count


