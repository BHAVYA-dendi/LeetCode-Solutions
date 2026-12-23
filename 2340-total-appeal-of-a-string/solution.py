class Solution:
    def appealSum(self, s: str) -> int:
        last = [-1] * 26
        cur = 0
        total = 0
        base = ord("a")

        for i, ch in enumerate(s):
            idx = ord(ch) - base
            cur += i - last[idx]
            last[idx] = i
            total += cur

        return total

