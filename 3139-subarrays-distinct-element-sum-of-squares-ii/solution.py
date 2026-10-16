
from typing import List

class Solution:
    def sumCounts(self, nums: List[int]) -> int:
        MOD = 10**9 + 7
        n = len(nums)
        size = 4 * n

        sums = [0] * size
        squares = [0] * size
        lazy = [0] * size
        last = {}

        def apply(node, l, r, v):
            length = r - l + 1
            squares[node] = (
                squares[node]
                + 2 * v * sums[node]
                + v * v * length
            ) % MOD
            sums[node] = (sums[node] + v * length) % MOD
            lazy[node] = (lazy[node] + v) % MOD

        def push(node, l, r):
            if lazy[node] == 0 or l == r:
                return

            mid = (l + r) // 2
            v = lazy[node]
            apply(node * 2, l, mid, v)
            apply(node * 2 + 1, mid + 1, r, v)
            lazy[node] = 0

        def update(node, l, r, ql, qr):
            if ql <= l and r <= qr:
                apply(node, l, r, 1)
                return

            push(node, l, r)
            mid = (l + r) // 2

            if ql <= mid:
                update(node * 2, l, mid, ql, qr)
            if qr > mid:
                update(node * 2 + 1, mid + 1, r, ql, qr)

            sums[node] = (sums[node * 2] + sums[node * 2 + 1]) % MOD
            squares[node] = (
                squares[node * 2] + squares[node * 2 + 1]
            ) % MOD

        def query(node, l, r, ql, qr):
            if ql <= l and r <= qr:
                return squares[node]

            push(node, l, r)
            mid = (l + r) // 2
            result = 0

            if ql <= mid:
                result += query(node * 2, l, mid, ql, qr)
            if qr > mid:
                result += query(node * 2 + 1, mid + 1, r, ql, qr)

            return result % MOD

        ans = 0

        for i, x in enumerate(nums):
            p = last.get(x, -1)
            update(1, 0, n - 1, p + 1, i)
            ans = (ans + query(1, 0, n - 1, 0, i)) % MOD
            last[x] = i

        return ans

