class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        prefix = {0: 1}
        res = 0
        cur = 0
        for num in nums: 
            cur += num
            res += prefix.get(cur - k, 0)
            prefix[cur] = prefix.get(cur, 0) + 1
            
        return res