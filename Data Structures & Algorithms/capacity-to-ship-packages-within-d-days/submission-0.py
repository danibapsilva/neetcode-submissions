class Solution:
    def shipWithinDays(self, weights: List[int], days: int) -> int:
        l, r = max(weights), sum(weights)
        res = r
        while l <= r:
            middle = l + ((r - l) // 2)
            if self.canShip(weights, days, middle):
                res = min(res, middle)
                r = middle - 1
            else:
                l = middle + 1
        return res

    def canShip(self, weights: List[int], days: int, capacity: int) -> bool:
        currWeight, daysNeeded = 0, 1
        for weight in weights:
            if currWeight + weight > capacity:
                currWeight, daysNeeded = weight, daysNeeded + 1
            else:
                currWeight += weight
        return daysNeeded <= days
