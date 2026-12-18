from typing import List


class Solution:

  def maximumGap(self, nums: List[int]) -> int:
    n = len(nums)
    if n < 2:
      return 0

    low, high = min(nums), max(nums)
    if low == high:
      return 0

    bucket_size = max(1, (high - low) // (n - 1))
    bucket_count = (high - low) // bucket_size + 1
    buckets_min = [None] * bucket_count
    buckets_max = [None] * bucket_count

    for num in nums:
      idx = (num - low) // bucket_size
      if buckets_min[idx] is None or num < buckets_min[idx]:
        buckets_min[idx] = num
      if buckets_max[idx] is None or num > buckets_max[idx]:
        buckets_max[idx] = num

    max_gap = 0
    prev_max = low
    for b_min, b_max in zip(buckets_min, buckets_max):
      if b_min is not None:
        max_gap = max(max_gap, b_min - prev_max)
        prev_max = b_max

    return max_gap

