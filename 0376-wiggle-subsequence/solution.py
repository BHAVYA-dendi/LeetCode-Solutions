class Solution:
    def wiggleMaxLength(self, vals: list[int]) -> int:
        peak = valley = 1
        for a, b in zip(vals, vals[1:]):
            peak = valley + 1 if b > a else peak
            valley = peak + 1 if b < a else valley
        return max(peak, valley)

