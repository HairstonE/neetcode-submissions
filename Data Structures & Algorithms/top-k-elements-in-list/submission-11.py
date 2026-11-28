class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        # bucket sort

        nums_count = Counter(nums)

        buckets = [[] for _ in range(len(nums) + 1)] 

        for n, c in nums_count.items():
            buckets[c].append(n)
        
        res = []
        i = len(buckets) - 1
        for i in range(len(buckets) - 1, 0, -1):
            for n in buckets[i]:
                res.append(n)
                if len(res) == k:
                    return res
            
        return res
