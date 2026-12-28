class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:

        # 先看能不能缩小化问题
        # 状态就是text1和text2的最长公共子序列 翻译一下以m和n结尾的字符串的最长公共子序列
        # 选择就是增加子序列时算不选末尾的字符
        # abcde
        # ace

        # a a
        # a ab
        # ab ac
        # abc ace
        m, n = len(text1), len(text2)

        dp = [[0] * (n + 1) for _ in range(m + 1)]


        for i in range(1, m + 1):
            for j in range(1, n + 1):

                if text1[i - 1] == text2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1] + 1
                else:
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

        return dp[m][n]