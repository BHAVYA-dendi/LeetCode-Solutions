from typing import List


class Solution:

  def subArrayRanges(self, nums: List[int]) -> int:
    def sum_of_max(arr: List[int]) -> int:
      n = len(arr)
      total = 0
      stack = []
      for i in range(n + 1):
        while stack and (i == n or arr[stack[-1]] <= arr[i]):
          mid = stack.pop()
          left = stack[-1] if stack else -1
          total += arr[mid] * (mid - left) * (i - mid)
        stack.append(i)
      return total

    return sum_of_max(nums) + sum_of_max([-x for x in nums])

