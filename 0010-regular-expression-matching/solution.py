class Solution:
    def isMatch(self, s: str, p: str) -> bool:
        m = len(s)
        n = len(p)
        dp = [False] * (n + 1)
        dp[0] = True
        for j in range(2, n + 1):
            if p[j - 1] == "*":
                dp[j] = dp[j - 2]
        for i in range(1, m + 1):
            next_dp = [False] * (n + 1)
            si = s[i - 1]
            for j in range(1, n + 1):
                pj = p[j - 1]
                if pj == "*":
                    prev = p[j - 2]
                    next_dp[j] = next_dp[j - 2] or (
                        dp[j] and (prev == "." or prev == si)
                    )
                elif pj == "." or pj == si:
                    next_dp[j] = dp[j - 1]
            dp = next_dp
        return dp[n]

