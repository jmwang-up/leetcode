from typing import List

class Solution:
    def longestArithmetic(self, nums: List[int]) -> int:

        n = len(nums)
        prev = [1] * n
        prev_diff = [0] * n
        suff = [1] * n
        suff_diff = [0] * n
        # prev 为以i结尾的等差数列长度
        for i in range(1, n):
            diff = nums[i] - nums[i - 1]
            if nums[i] - nums[i - 1] == prev_diff[i - 1]:
                prev[i] = prev[i - 1] + 1
            else:
                prev[i] += 1
                diff = nums[i] - nums[i - 1]

            prev_diff[i] = diff
        # print(prev)
        if max(prev) == n:
            return n
        # suff 以i开头的等差数列长度
        for i in range(n - 2, -1, -1):
            diff = nums[i + 1] - nums[i]
            if nums[i + 1] - nums[i] == suff_diff[i + 1]:
                suff[i] = suff[i + 1] + 1
            else:
                suff[i] += 1
                diff = nums[i + 1] - nums[i]

            suff_diff[i] = diff

        # print(f"prev:{prev}, prev_diff:{prev_diff}, suff:{suff}, suff_diff:{suff_diff}")
        ans = max(max(prev), max(suff)) + 1

        for i in range(1, n - 1):

            d = nums[i + 1] - nums[i - 1]
            if d % 2 != 0:
                continue
            diff = d // 2
            if prev_diff[i - 1] == diff:
                ans = max(ans, prev[i - 1] + 2)

            if suff_diff[i + 1] == diff:
                ans = max(ans, suff[i + 1] + 2)

            if prev_diff[i - 1] == diff and suff_diff[i + 1] == diff:
                ans = max(prev[i - 1] + suff[i + 1] + 1, ans)

        return ans