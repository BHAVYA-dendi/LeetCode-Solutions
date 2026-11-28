from math import gcd, lcm
from typing import List


class Solution:

  def maxLength(self, nums: List[int]) -> int:
    n = len(nums)
    ans = 2
    prod = 1
    left = 0

    for right in range(n):
      while gcd(prod, nums[right]) > 1:
        prod //= nums[left]
        left += 1
      prod *= nums[right]
      ans = max(ans, right - left + 1)

    return ans

