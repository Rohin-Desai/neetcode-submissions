class Solution:
    def carFleet(self, target: int, position: List[int], speed: List[int]) -> int:
        fleetCount = 0
        currFleetTime = 0
        cars = []
        for i in range(len(speed)):
            ps = (position[i], speed[i])
            cars.append(ps)
        cars.sort(key=lambda x: x[0], reverse=True)
        for i in range(len(cars)):
            p,s = cars[i]
            t = self.time(target,p,s)
            if fleetCount == 0:
                fleetCount += 1
                currFleetTime = t
            else:
                if t > currFleetTime:
                    fleetCount += 1
                    currFleetTime = t
                else: #t <= currFleetTime
                    pass #this car just merges with fleet and becomes part of it.. Ignore it.           
        return fleetCount



    
    def time(self, target, p, s):
        t = float('inf')
        if s > 0:
            t = (target - p)/s
        return t