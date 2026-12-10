from typing import List

class Solution:
    def maxSubArray(self, nums: List[int]) -> int:

        n = len(nums)
        l, r = 0, 0

        windows_sum = float('-inf')
        max_sum = 0
        while r < n:

            max_sum += nums[r]
            r += 1

            windows_sum = max(windows_sum, max_sum)

            # 最大的连续子数组和肯定以正数开头
            while windows_sum < 0:

                windows_sum -= nums[l]
                l += 1
        return windows_sum