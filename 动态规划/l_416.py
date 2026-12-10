class Solution:
    def canPartition(self, nums: list[int]) -> bool:

        sum_val = sum(nums)


        if sum_val % 2 != 0:
            return False

        target = sum_val // 2

        n = len(nums)
        # 前i个元素，和为x的状态，前0个元素, 和为0
        dp = [[False] * (target + 1) for _ in range(n + 1)]

        # 前i个元素中，和为0的子集是可以找到的
        for x in dp:
            x[0] = True

        for i in range(n + 1):

            for j in range(1, target + 1):
                # 状态转移公式
                # dp[j] 和为j的子集是否存在取决于dp[j - nums[i]]是否存在，要是存在
                # 加上nums[i] 刚好装满
                if j - nums[i] < 0:
                    # 说明装不下了
                    dp[i][j] = dp[i - 1][j]
                else:
                    # 如果大于0 说明还能装，装或者不装
                    dp[i][j] = dp[i - 1][j] or dp[i - 1][j - nums[i]]

        return dp[n][target]

        
        