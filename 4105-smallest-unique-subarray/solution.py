from collections import Counter
from typing import List


class Solution:

  def smallestUniqueSubarray(self, nums: List[int]) -> int:
    n = len(nums)
    B1, M1 = 1315423911, 10**9 + 7
    B2, M2 = 2654435761, 10**9 + 9

    def has_unique(length: int) -> bool:
      h1 = h2 = 0
      p1 = pow(B1, length, M1)
      p2 = pow(B2, length, M2)

      for i in range(length):
        h1 = (h1 * B1 + nums[i]) % M1
        h2 = (h2 * B2 + nums[i]) % M2

      counts = Counter([(h1, h2)])

      for i in range(length, n):
        h1 = (h1 * B1 + nums[i] - nums[i - length] * p1) % M1
        h2 = (h2 * B2 + nums[i] - nums[i - length] * p2) % M2
        counts[(h1, h2)] += 1

      return 1 in counts.values()

    low, high = 1, n
    while low < high:
      mid = (low + high) // 2
      if has_unique(mid):
        high = mid
      else:
        low = mid + 1

    return low

