class Solution:
    def numOfSubarrays(self, arr: list[int]) -> int:
        MOD = 10**9 + 7
        even_count = 1  
        odd_count = 0
        prefix_sum = 0
        total_subarrays = 0

        for num in arr:
            prefix_sum += num
            if prefix_sum % 2 == 1:
                total_subarrays = (total_subarrays + even_count) % MOD
                odd_count += 1
            else:
                total_subarrays = (total_subarrays + odd_count) % MOD
                even_count += 1

        return total_subarrays

