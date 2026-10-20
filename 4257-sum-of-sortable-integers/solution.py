from typing import List

class Solution:
    def sortableIntegers(self, nums: List[int]) -> int:
        n = len(nums)

        pref_max = [0] * (n + 1)
        suff_min = [float('inf')] * (n + 1)
        drops = [0] * n

        for i in range(n):
            pref_max[i + 1] = max(pref_max[i], nums[i])

        for i in range(n - 1, -1, -1):
            suff_min[i] = min(suff_min[i + 1], nums[i])

        for i in range(1, n):
            drops[i] = drops[i - 1] + (nums[i - 1] > nums[i])

        ans = 0

        for k in range(1, n + 1):
            if n % k:
                continue

            ok = True

            for start in range(0, n, k):
                end = start + k - 1

                # A block must have at most one circular descent
                count = drops[end] - (drops[start] if start > 0 else 0)
                if nums[end] > nums[start]:
                    count += 1

                if count > 1:
                    ok = False
                    break

                # Blocks must remain globally ordered
                if start > 0 and pref_max[start] > suff_min[start]:
                    ok = False
                    break

            if ok:
                ans += k

        return ans
