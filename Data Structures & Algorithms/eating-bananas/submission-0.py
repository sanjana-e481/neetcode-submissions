from math import ceil
class Solution:
    def minEatingSpeed(self, piles: List[int], h: int) -> int:
        l = 1
        r = max(piles)
        print(f"h: {h}")
        print(f"piles: {piles}")
        def eatingTime(arr, k):
            hours = 0
            for bananas in arr:
                hours += ceil(bananas / k)
            print(f"k: {k}, eatingTime: {hours}")
            return hours

        while l <= r:
            k = (l + r) // 2
            if eatingTime(piles, k) <= h:
                r = k - 1
            else:
                l = k + 1
    
        return r + 1