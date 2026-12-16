from typing import List


class Solution:

  def maxDistance(self, arrays: List[List[int]]) -> int:
    min_val = arrays[0][0]
    max_val = arrays[0][-1]
    ans = 0

    for arr in arrays[1:]:
      ans = max(ans, arr[-1] - min_val, max_val - arr[0])
      if arr[0] < min_val:
        min_val = arr[0]
      if arr[-1] > max_val:
        max_val = arr[-1]

    return ans

