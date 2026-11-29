class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        start, end = newInterval
        i = 0
        while i < len(intervals) and intervals[i][0] < start:
            i += 1
        intervals.insert(i, newInterval)
        # print(intervals)
        res = [intervals[0]]
        for s2, e2 in intervals[1:]:
            s1, e1 = res.pop()
            if s2 <= e1:
                res.append([s1, max(e1, e2)])
            else:
                res.append([s1, e1])
                res.append([s2, e2])
        return res
