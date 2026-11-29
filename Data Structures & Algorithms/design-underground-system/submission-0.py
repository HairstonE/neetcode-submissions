class UndergroundSystem:
    def __init__(self):
        self.active = {}  # id: (stationName, t)
        self.stats = {}  # (s name, d name) = [total, runs]

    def checkIn(self, id: int, stationName: str, t: int) -> None:
        self.active[id] = (stationName, t)

    def checkOut(self, id: int, stationName: str, t: int) -> None:
        start, st = self.active[id]
        if (start, stationName) not in self.stats:
            self.stats[(start, stationName)] = [t - st, 1]
        else:
            self.stats[(start, stationName)][0] += (t - st)
            self.stats[(start, stationName)][1] += 1
        # print(self.stats)

    def getAverageTime(self, startStation: str, endStation: str) -> float:
        return self.stats[(startStation, endStation)][0] / self.stats[(startStation, endStation)][1]
