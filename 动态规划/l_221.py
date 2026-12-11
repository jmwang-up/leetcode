from typing import List

class Solution:
    def maximalSquare(self, matrix: List[List[str]]) -> int:
        # dp[i][j]是以i j为右下角的正方形的边长

        m = len(matrix)
        n = len(matrix[0])

        # dp = [[0 for _ in range(n)] for _ in range(m)]

        # for i in range(n):
        #     dp[0][i] = matrix[0][i]


        # for i in range(m):
        #     dp[i][0] = matrix[i][0]


        # for i in range(1, m):
        #     for j in range(1, n):
        #         if matrix[i][j] == 1:
        #             dp[i][j] = min(dp[i - 1][j - 1], dp[i - 1][j], dp[i][j - 1]) + 1

        # res = []
        # for i in range(m):
        #     for j in range(n):
        #         res.append(dp[i][j] ** 1)

        # return max(res)
        @cache
        def dfs(i, j):
            if i == 0 or j == 0:
                return int(matrix[i][j])
            if matrix[i][j] == '1':
                return min(dfs(i - 1, j - 1), dfs(i - 1, j), dfs(i, j - 1)) + 1
            return 0

        res = 0
        for i in range(m):
            for j in range(n):
                res = max(res, dfs(i, j))

        return res