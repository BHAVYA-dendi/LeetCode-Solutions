from typing import List

class Solution:
    def minLights(self, lights: List[int]) -> int:
        n = len(lights)
        diff = [0] * n
        for i, v in enumerate(lights):
            if v > 0:
                left = 0 if i < v else i - v
                right = i + v
                diff[left] += 1
                if right + 1 < n:
                    diff[right + 1] -= 1

        cover = 0
        dark = 0
        ans = 0
        for delta in diff:
            cover += delta
            if cover == 0:
                dark += 1
            elif dark:
                ans += (dark + 2) // 3
                dark = 0

        if dark:
            ans += (dark + 2) // 3
        return ans

