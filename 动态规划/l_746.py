class Solution:
    def minCostClimbingStairs(self, cost: list[int]) -> int:
        
        n = len(cost)

        # dp[i] i台阶时的花费是什么
        dp = [0] * (n + 1)

        for i in range(2, n + 1):
            # dp[i] 需要看i-1的花费还是i-2的花费小
            dp[i] = min(dp[i - 1] + cost[i - 1], dp[i - 2] + cost[i - 2])
        
        print(dp)
        return dp[-1]