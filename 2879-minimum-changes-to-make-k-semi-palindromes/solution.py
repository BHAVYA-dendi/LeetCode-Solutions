from math import inf

class Solution:
    def minimumChanges(self, s: str, k: int) -> int:
        n = len(s)
        
        divisors = [[] for _ in range(n + 1)]
        for d in range(1, n):
            for length in range(2 * d, n + 1, d):
                divisors[length].append(d)
                
        cost = [[inf] * n for _ in range(n)]
        for i in range(n):
            for j in range(i + 1, n):
                length = j - i + 1
                min_changes = inf
                for d in divisors[length]:
                    changes = 0
                    for offset in range(d):
                        left = i + offset
                        right = j - d + 1 + offset
                        while left < right:
                            if s[left] != s[right]:
                                changes += 1
                            left += d
                            right -= d
                    if changes < min_changes:
                        min_changes = changes
                cost[i][j] = min_changes

        dp = [[inf] * (n + 1) for _ in range(k + 1)]
        dp[0][0] = 0
        
        for p in range(1, k + 1):
            for i in range(2 * p, n + 1):
                for prev in range(2 * (p - 1), i - 1):
                    if dp[p - 1][prev] + cost[prev][i - 1] < dp[p][i]:
                        dp[p][i] = dp[p - 1][prev] + cost[prev][i - 1]
                        
        return dp[k][n]

