from math import inf
from typing import List


class Solution:

  def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
    dp = [0] * (budget + 1)
    min_price = inf

    for factor, price in items:
      min_price = min(min_price, price)
      gain = sum(other_factor % factor == 0 for other_factor, _ in items)
      for b in range(budget, price - 1, -1):
        dp[b] = max(dp[b], dp[b - price] + gain)

    return max(
        items_gained + (budget - spent) // min_price
        for spent, items_gained in enumerate(dp)
    )

