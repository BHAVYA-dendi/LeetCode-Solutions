from itertools import accumulate
from typing import List


class Solution:

  def minimumCost(self, nums: List[int], cost: List[int], k: int) -> int:
    n = len(nums)
    prefix_nums = list(accumulate(nums, initial=0))
    prefix_cost = list(accumulate(cost, initial=0))
    total_cost = prefix_cost[n]
    dp = [0] * (n + 1)

    for l in range(n - 1, -1, -1):
      best = min(
          dp[r + 1] + prefix_nums[r + 1] * (prefix_cost[r + 1] - prefix_cost[l])
          for r in range(l, n)
      )
      dp[l] = best + k * (total_cost - prefix_cost[l])

    return dp[0]

