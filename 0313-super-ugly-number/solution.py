
class Solution:
    def nthSuperUglyNumber(self, n: int, primes: List[int]) -> int:
        dp = [1] * n
        k = len(primes)
        idx = [0] * k

        for i in range(1, n):
            candidates = [
                dp[idx[j]] * primes[j]
                for j in range(k)
            ]
            dp[i] = min(candidates)

            for j in range(k):
                if candidates[j] == dp[i]:
                    idx[j] += 1

        return dp[n - 1]

