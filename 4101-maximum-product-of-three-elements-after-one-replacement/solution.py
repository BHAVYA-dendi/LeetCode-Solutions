from heapq import nlargest
from typing import List


class Solution:

  def maxProduct(self, nums: List[int]) -> int:
    a, b = nlargest(2, map(abs, nums))
    return 100000 * a * b

