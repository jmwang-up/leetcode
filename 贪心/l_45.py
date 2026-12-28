class Solution:
    def jump(self, nums: list[int]) -> int:

        # # 最多是n - 1 次
        # n = len(nums)

        # dp = [float('inf') for _ in range(n)]

        # dp[0] = 0
        # dp[1] = 1

        # for i in range(n):

        #     for k in range(1, min(nums[i], n - i - 1) + 1):

        #         dp[i + k] = min(dp[i] + 1, dp[i + k])
        # return dp[-1]

        # 当前位置最大距离
        if len(nums) == 1:
            return 0

        max_end = 0
        step = 0
        end = 0
        n = len(nums)
        for i in range(n):

            max_end = max(max_end, i + nums[i])

            if i == end:
                end = max_end
                step += 1
                if max_end >= n - 1:
                    break

        return step
