class Solution:
    def minFallingPathSum(self, matrix: list[list[int]]) -> int:
        """
        # 状态转移工程是i j位置下降路径的和
        """
        m = len(matrix)
        n = len(matrix[0])

        # dp = [[0 for _ in range(n)] for _ in range(m)]

        # for i in range(n):
        #     dp[0][i] = matrix[0][i]

        # for i in range(1, m):
        #     for j in range(n):
        #         if j == 0:
        #             dp[i][j] = min(dp[i - 1][j + 1], dp[i - 1][j]) +  matrix[i][j]
        #         elif j == n - 1:
        #             dp[i][j] = min(dp[i - 1][j - 1], dp[i - 1][j]) +  matrix[i][j]
        #         else:
        #             dp[i][j] = min(dp[i - 1][j - 1], dp[i - 1][j + 1], dp[i - 1][j]) + matrix[i][j]
        
        # return min(dp[-1])

        @cache
        def dfs(i, j):
            if i == 0:
                return matrix[i][j]
            if j == 0:
                return min(dfs(i - 1, j + 1), dfs(i - 1, j)) + matrix[i][j]

            if j == n - 1:
                return min(dfs(i - 1, j - 1), dfs(i - 1, j)) + matrix[i][j]
            return min(dfs(i - 1, j - 1), dfs(i - 1, j + 1), dfs(i - 1, j)) + matrix[i][j]

        return min(dfs(m - 1, i) for i in range(n))