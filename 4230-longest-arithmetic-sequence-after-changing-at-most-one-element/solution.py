from typing import List


class Solution:

  def longestArithmetic(self, nums: List[int]) -> int:
    n = len(nums)
    pre = [1] * n
    pre[1] = 2
    for i in range(2, n):
      if nums[i] - nums[i - 1] == nums[i - 1] - nums[i - 2]:
        pre[i] = pre[i - 1] + 1
      else:
        pre[i] = 2

    suf = [1] * n
    suf[n - 2] = 2
    for i in range(n - 3, -1, -1):
      if nums[i + 1] - nums[i] == nums[i + 2] - nums[i + 1]:
        suf[i] = suf[i + 1] + 1
      else:
        suf[i] = 2

    ans = max(suf[1] + 1, pre[n - 2] + 1)
    for i in range(1, n - 1):
      ans = max(ans, pre[i - 1] + 1, suf[i + 1] + 1)
      diff = nums[i + 1] - nums[i - 1]
      if diff % 2 == 0:
        d = diff // 2
        merged = 3
        if i >= 2 and nums[i - 1] - nums[i - 2] == d:
          merged += pre[i - 1] - 1
        if i <= n - 3 and nums[i + 2] - nums[i + 1] == d:
          merged += suf[i + 1] - 1
        ans = max(ans, merged)

    return ans

