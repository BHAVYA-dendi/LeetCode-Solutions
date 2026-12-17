from typing import List


class Solution:

  def threeSumClosest(self, nums: List[int], target: int) -> int:
    nums.sort()
    n = len(nums)
    closest = nums[0] + nums[1] + nums[2]

    for i in range(n - 2):
      if i > 0 and nums[i] == nums[i - 1]:
        continue

      min_sum = nums[i] + nums[i + 1] + nums[i + 2]
      if min_sum > target:
        if abs(min_sum - target) < abs(closest - target):
          closest = min_sum
        break

      max_sum = nums[i] + nums[n - 2] + nums[n - 1]
      if max_sum < target:
        if abs(max_sum - target) < abs(closest - target):
          closest = max_sum
        continue

      left, right = i + 1, n - 1
      while left < right:
        curr = nums[i] + nums[left] + nums[right]
        if curr == target:
          return target

        if abs(curr - target) < abs(closest - target):
          closest = curr

        if curr < target:
          left += 1
          while left < right and nums[left] == nums[left - 1]:
            left += 1
        else:
          right -= 1
          while left < right and nums[right] == nums[right + 1]:
            right -= 1

    return closest

