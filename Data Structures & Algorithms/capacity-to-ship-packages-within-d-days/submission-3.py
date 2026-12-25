class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l,r = max(weights), sum(weights)
        res = r

        def isDays(cap):
            day,currCap = 1, cap

            for w in weights:
                if currCap - w < 0:
                    day += 1
                    currCap = cap 
                currCap -= w
            return day <= days 

        while l <= r:
            cap = (l + r) // 2

            if isDays(cap):
                res = min(res, cap)
                r = cap - 1
            else:
                l = cap + 1
        return res 
        