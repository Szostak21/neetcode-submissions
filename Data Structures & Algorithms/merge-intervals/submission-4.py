class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort(key=lambda x : x[0])
        res = []

        for inv in intervals:
            if not res or res[-1][1] < inv[0]:
                res.append(inv)
            elif res[-1][1] < inv[1]:
                res[-1][1] = inv[1]

        return res