class Solution:
    def intervalIntersection(self, firstList: List[List[int]], secondList: List[List[int]]) -> List[List[int]]:
        if not firstList or not secondList: return []
        res = [] 
        i1, i2 = 0, 0
        while i1 < len(firstList) and i2 < len(secondList):
            s1, e1 = firstList[i1]
            s2, e2 = secondList[i2]
            cand = [max(s1, s2), min(e1, e2)]
            if cand[0] <= cand[1]:
                res.append(cand)
            if e1 < e2:
                i1 += 1
            else:
                i2 += 1
            
        return res
