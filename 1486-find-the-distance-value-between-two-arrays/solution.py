
from typing import List
from bisect import bisect_left

class Solution:
    def findTheDistanceValue(
        self, arr1: List[int], arr2: List[int], d: int
    ) -> int:

        arr2.sort()
        count = 0

        for x in arr1:
            i = bisect_left(arr2, x)

            valid = True

            if i < len(arr2) and arr2[i] - x <= d:
                valid = False

            if i > 0 and x - arr2[i - 1] <= d:
                valid = False

            if valid:
                count += 1

        return count

