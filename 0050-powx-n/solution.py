
class Solution:
    def myPow(self, x: float, n: int) -> float:
        exp = abs(n)
        ans = 1.0

        while exp:
            if exp & 1:
                ans *= x
            x *= x
            exp >>= 1

        if n < 0:
            ans = 1.0 / ans

        return ans

