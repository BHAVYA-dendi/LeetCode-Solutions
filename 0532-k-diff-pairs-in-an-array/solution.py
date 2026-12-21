from collections import Counter
from typing import List


class Solution:

  def findPairs(self, nums: List[int], k: int) -> int:
    counts = Counter(nums)
    if k == 0:
      return sum(1 for freq in counts.values() if freq > 1)
    return sum(1 for x in counts if x + k in counts)

