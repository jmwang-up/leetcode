class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        """
        给你两个单词 word1 和 word2， 请返回将 word1 转换成 word2 所使用的最少操作数。

        你可以对一个单词进行如下三种操作：

        插入一个字符
        删除一个字符
        替换一个字符

        word1 = "horse", word2 = "ros"
        以i个元素和j个元素的，操作次数就是状态，i 和 j是
        'h' | 'r' dp[i - 1][j - 1]
        'ho' | 'h' dp[i + 1][j] + 1 (插入一个), 删除dp[i][j - 1] + 1, 替换一个dp[i - 1][j - 1] + 1 
        """


        m = len(word1)
        n = len(word2)

        dp = [[0] * (n + 1) for _ in range(m + 1)]

        # word1为空字符，需要插入字符
        for j in range(n + 1):
            dp[0][j] = j

        # word2为空字符，需要删除
        for i in range(m + 1):
            dp[i][0] = i

        for i in range(1, m + 1):
            for j in range(1, n + 1):

                if word1[i - 1] == word2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1]
                else:
                    # 不相等有3个操作
                    # 删除 dp[i - 1][j] + 1
                    # 插入 dp[i][j - 1] + 1
                    # 替换 dp[i - 1][j - 1] + 1
                    dp[i][j] = min(
                        dp[i - 1][j] + 1,
                        dp[i][j - 1] + 1,
                        dp[i - 1][j - 1] + 1
                    )
        return dp[m][n]
        






        pass