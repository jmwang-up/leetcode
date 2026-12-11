class Solution:
    def isSubsequence(self, s: str, t: str) -> bool:
        # 自己的解法
        """
        a h b g d c 
        a h a b g d c
        匹配到a的有2个位置, 0 1
        """
        # if not s:
        #     return True

        # def isexist(c, start):
        #     for i in range(start, len(t)):
        #         v = t[i] 
        #         if c == v:
        #             return True, i
        #     return 
        # start = 0
        # for i, c in enumerate(s):
        #     res = isexist(c, start)
        #     if not res[0]:
        #         return False
        #     start = res[1] + 1
        #     if i == len(s) - 1:
        #         return True

        # return False


        # 解法1 双指针
        # m = len(s)
        # n = len(t)

        # l1, l2 = 0, 0

        # while l1 < m and l2 < n:

        #     if s[l1] == t[l2]:
        #         l1 += 1
        #     l2 += 1

        # return l1 == m

        # 动态规划1
        # 动态转移方程是i表示s中i结尾 j表示t中j结尾, 所以dp[i][j]表示最长公共子序列的长度。
        # dp = [[0] * m for _ in range(n)]

        # for i in range(1, m):
        #     for j in range(1, n):
        #         if s[i] == t[j]:
        #             dp[i][j] = dp[i - 1][j - 1] + 1
        #         else:
        #             dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])

        # return dp[m][n] == m

        # 把从下标i开始获取字符a作为状态转移公式
        # dp[i][a] = 1

        # 如果a = t[i], dp[i][a] = i, 即从下标i开始a第一次出现的下标是i
        # 如果a != t[i], dp[i][a] = dp[i + 1][a], 移动下标继续找
        n = len(t)
        # m = len(s)
    
        dp = [[n] * 26 for _ in range(n + 1)]

        for i in range(n - 1, -1, -1):
            for c in range(26):
                if ord(t[i]) - ord('a') == c:
                    dp[i][c] = i
                else:
                    dp[i][c] = dp[i + 1][c]
        pos = 0
        for ch in s:

            if dp[pos][ord(ch) - ord('a')] == n:
                return False

            pos = dp[pos][ord(ch) - ord('a')] + 1

        return True
        

if __name__ == "__main__":

    so = Solution()
    print(so.isSubsequence('abc', "ahbgdc"))
