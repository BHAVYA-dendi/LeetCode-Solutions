class Solution:
    def integerReplacement(self, val: int) -> int:
        steps = 0
        while val > 1:
            val = val >> 1 if val % 2 == 0 else (val - 1 if val == 3 or val % 4 == 1 else val + 1)
            steps += 1
        return steps

