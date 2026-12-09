from math import inf
from typing import List


class Solution:

  def minimumAverageDifference(self, nums: List[int]) -> int:
    n = len(nums)
    ans = 0
    min_diff = inf
    prefix = 0
    suffix = sum(nums)

    for i, x in enumerate(nums):
      prefix += x
      suffix -= x
      left_avg = prefix // (i + 1)
      right_avg = 0 if i == n - 1 else suffix // (n - i - 1)
      diff = abs(left_avg - right_avg)

      if diff < min_diff:
        min_diff = diff
        ans = i

    return ans

