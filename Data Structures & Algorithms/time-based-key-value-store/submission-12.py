class TimeMap:
    def __init__(self):
        self.m = defaultdict(list)

    def set(self, key: str, value: str, timestamp: int) -> None:
        self.m[key].append((timestamp, value))

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.m:
            return ""
        values = self.m.get(key)
        # print(values, timestamp)
        lo, hi = 0, len(values) - 1
        res = -1
        while lo <= hi:
            mid = (lo + hi) // 2
            # print(values[mid][0])
            if values[mid][0] <= timestamp:
                res = max(mid, res)
                lo = mid + 1
            else:
                hi = mid - 1
        return values[res][1] if res >= 0 else ""
