class Solution:
    def minimumTotal(self, triangle: list[list[int]]) -> int:
        
        n = len(triangle)
        # dp = [[float('inf') for _ in range(n)] for _ in range(n)]
        # dp[0][0] = triangle[0][0]
        # for i in range(1, n):
        #     for j in range(len(triangle[i])):
        #         if j - 1 >= 0:
        #             dp[i][j] = min(dp[i - 1][j], dp[i - 1][j - 1]) + triangle[i][j]
        #         else:
        #             dp[i][j] = dp[i - 1][j] + triangle[i][j]
        # # print(dp)
        # return min(dp[-1])

        def dfs(i, j):

            if i == 0:
                return triangle[0][0]
            for j in range(len(triangle[i])):
                if j - 1 >= 0:
                    res =  min(dfs(i - 1), dfs(i - 1, j - 1)) + triangle[i][j]
                else:
                    res = dfs(i - 1) + triangle[i][j]
            return res
        
        return dfs(n - 1, 0)
        
            

