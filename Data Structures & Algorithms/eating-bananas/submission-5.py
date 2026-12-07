class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l, r = 1, max(piles)

        res = r

        while l <= r:
            k = (l+r)//2

            hour = 0
            for p in piles:
                hour += (p - 1)//k + 1
            if hour <= h:
                res = k
                r = k - 1
            elif hour > h:
                l = k + 1

        return res