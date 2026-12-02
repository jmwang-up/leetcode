class Solution:
    def maxProduct(self, nums: list[int]) -> int:

        n = len(nums)

        dp_max = [0] * n
        dp_min = [0] * n

        for i in range(1, n):
            # 如果全是正数, 这样写是对的
            dp_max[i] = max(dp_max[i - 1] * nums[i], dp_min[i - 1] * nums[i], nums[i])
            dp_min[i] = min(dp_max[i - 1] * nums[i], dp_min[i - 1] * nums[i], nums[i])

        return max(dp_max)
