from typing import List

class Solution:
    def maxProfit(
        self, n: int, edges: List[List[int]], score: List[int]
    ) -> int:
        pre = [0] * n
        for u, v in edges:
            pre[v] |= 1 << u

        size = 1 << n
        full = size - 1
        dp = [-1] * size
        dp[0] = 0

        for mask in range(size):
            cur = dp[mask]
            if cur == -1:
                continue
            pos = mask.bit_count() + 1
            avail = full ^ mask
            while avail:
                lsb = avail & -avail
                avail ^= lsb
                node = lsb.bit_length() - 1
                need = pre[node]
                if (mask & need) == need:
                    nxt = mask | lsb
                    val = cur + score[node] * pos
                    if val > dp[nxt]:
                        dp[nxt] = val

        return dp[full]

