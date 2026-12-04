class Solution:
    def dailyTemperatures(self, temperatures: List[int]) -> List[int]:
        s = []
        ts = temperatures
        res = [0] * len(ts)
        for i in range(len(ts)):
            while s and ts[s[-1]] < ts[i]:
                _i = s.pop()
                res[_i] = i - _i
            s.append(i)
        return res
