from typing import List


class Solution:
    def minimumSumSubarray(self, nums: List[int], l: int, r: int) -> int:
        n = len(nums)
        min_sum = float('inf')

        for i in range(n):
            current_sum = 0
            for j in range(i, n):
                current_sum += nums[j]
                length = j - i + 1

                if length > r:
                    break

                if length >= l and current_sum > 0:
                    min_sum = min(min_sum, current_sum)

        return int(min_sum) if min_sum != float('inf') else -1


if __name__ == "__main__":
    sol = Solution()
    print(sol.minimumSumSubarray([3, -2, 1, 4], 2, 3))
    print(sol.minimumSumSubarray([-2, 2, -3, 1], 2, 4))
    print(sol.minimumSumSubarray([1, 2, 3, 4], 2, 4))

