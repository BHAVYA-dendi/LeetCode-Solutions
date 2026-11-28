from collections import defaultdict
import heapq
from math import inf
from typing import List


class Solution:

  def minOperations(self, nums: List[int], x: int, k: int) -> int:
    n = len(nums)
    low, high = [], []
    delayed = defaultdict(int)
    low_size = high_size = 0
    low_sum = high_sum = 0

    def prune(heap, is_low):
      while heap:
        val = -heap[0] if is_low else heap[0]
        if delayed[val] > 0:
          delayed[val] -= 1
          heapq.heappop(heap)
        else:
          break

    def rebalance():
      nonlocal low_size, high_size, low_sum, high_sum
      if low_size > high_size + 1:
        val = -heapq.heappop(low)
        low_size -= 1
        low_sum -= val
        heapq.heappush(high, val)
        high_size += 1
        high_sum += val
        prune(low, True)
      elif high_size > low_size:
        val = heapq.heappop(high)
        high_size -= 1
        high_sum -= val
        heapq.heappush(low, -val)
        low_size += 1
        low_sum += val
        prune(high, False)

    costs = [0] * (n - x + 1)

    for i, num in enumerate(nums):
      if not low or num <= -low[0]:
        heapq.heappush(low, -num)
        low_size += 1
        low_sum += num
      else:
        heapq.heappush(high, num)
        high_size += 1
        high_sum += num
      rebalance()

      if i >= x:
        out = nums[i - x]
        delayed[out] += 1
        if out <= -low[0]:
          low_size -= 1
          low_sum -= out
          if out == -low[0]:
            prune(low, True)
        else:
          high_size -= 1
          high_sum -= out
          if high and out == high[0]:
            prune(high, False)
        rebalance()

      if i >= x - 1:
        med = -low[0]
        costs[i - x + 1] = (med * low_size - low_sum) + (
            high_sum - med * high_size
        )

    dp = [0] * (n + 1)
    for _ in range(k):
      new_dp = [inf] * (n + 1)
      for i in range(x, n + 1):
        new_dp[i] = min(new_dp[i - 1], dp[i - x] + costs[i - x])
      dp = new_dp

    return dp[n]

