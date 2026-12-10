class Solution:
    def uniquePathsWithObstacles(self, obstacleGrid: list[list[int]]) -> int:
         
        # if m == 1 or n == 1:
        #     return 1
        #dp[i][j] 到坐标(i, j)的路径数量
        # 如果i - 1 和 j - 1 都大于=0 
        # dp[i][j] = dp[i - 1][j] + dp[i][j - 1]
        # 如果j - 1小于0, 只能从上边下来 dp[i][j] = dp[i - 1][j]
        # 如果i - 1 小于0, 只能从左边下来 dp[i][j] = dp[i][j - 1]
        # dp[0][1] = 1
        # dp[1][0] = 1
        m = len(obstacleGrid)
        n = len(obstacleGrid[0])
        dp = [[ 0 for _ in range(n)] for _ in range(m)]
        
        for i in range(m):
            if obstacleGrid[i][0] == 1:
                break
            dp[i][0] = 1

        for j in range(n):
            if obstacleGrid[0][j] == 1:
                break
            dp[0][j] = 1

        # dp[1][1] = 2
        # print(dp)
        for i in range(1, m):
            for j in range(1, n):
                # if i - 1 > 0 and j - 1 > 0:
                if obstacleGrid[i][j] == 1:
                    continue
                dp[i][j] = dp[i - 1][j] + dp[i][j - 1]

        return dp[-1][-1]