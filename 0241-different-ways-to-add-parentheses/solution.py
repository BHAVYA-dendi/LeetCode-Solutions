
from functools import lru_cache
from typing import List

class Solution:
    def diffWaysToCompute(self, expression: str) -> List[int]:

        @lru_cache(None)
        def solve(s):
            res = []

            for i, ch in enumerate(s):
                if ch in "+-*":
                    left = solve(s[:i])
                    right = solve(s[i + 1:])

                    for a in left:
                        for b in right:
                            if ch == "+":
                                res.append(a + b)
                            elif ch == "-":
                                res.append(a - b)
                            else:
                                res.append(a * b)

            if not res:
                return [int(s)]

            return res

        return solve(expression)

