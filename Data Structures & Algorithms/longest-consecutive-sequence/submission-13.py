class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        seen = set(nums)
        res = 0 
        for n in nums: 
            if n - 1 not in seen:
                num = n 
                count = 0
                while num in seen:
                    count += 1 
                    num += 1
                res = max(res, count)
        return res