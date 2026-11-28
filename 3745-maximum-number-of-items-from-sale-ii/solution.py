from typing import List


class Solution:

  def maximumSaleItems(self, items: List[List[int]], budget: int) -> int:
    max_factor = max(factor for factor, _ in items)

    freq = [0] * (max_factor + 1)
    for factor, _ in items:
      freq[factor] += 1

    gain = [0] * (max_factor + 1)
    for f in range(1, max_factor + 1):
      if freq[f] > 0:
        total_multiples = 0
        for mult in range(f, max_factor + 1, f):
          total_multiples += freq[mult]
        gain[f] = total_multiples - 1

    items.sort(key=lambda x: x[1])
    min_price = items[0][1]
    total_items = 0

    for factor, price in items:
      if price >= 2 * min_price:
        break

      available_deals = gain[factor]
      if available_deals > 0:
        can_buy = min(available_deals, budget // price)
        total_items += can_buy * 2
        budget -= can_buy * price

    total_items += budget // min_price

    return total_items

