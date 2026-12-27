class Solution:
    def increasingTriplet(self, vals: list[int]) -> bool:
        lo = mid = float("inf")
        for x in vals:
            lo, mid = (x, mid) if x <= lo else ((lo, x) if x <= mid else (lo, mid))
            if x > mid:
                return True
        return False

