class Solution:
    def maxProfit(self, prices: list[int]) -> int:

        # dp[i][0] 表示第i天没有持有股票的利润
        # dp[i - 1][0] 按兵不动过来的，有可能是卖掉了dp[i - 1][1] + price[i]
        # dp[i][0] = max(dp[i - 1][0], dp[i - 1][1] + price[i])

        # dp[i][1] 表示第i天持有股票的利润
        # 前一天没有，今天刚买的， 前一天就有，今天按兵不懂
        # dp[i][1] = -preces[i], dp[i - 1][1]
        # 状态就是持有股票 或者没有持有股票

        # 选择就是购入/卖掉/按兵不动

        dp = [[0,0] for _ in range(len(prices))]

        for i in range(1, len(prices)):

            dp[i][0] = max(
                dp[i - 1][0], dp[i - 1][1] + prices[i]
            )

            dp[i][1] = max(
                -prices[i],
                dp[i - 1][1]
            )

        return dp[-1][0]
