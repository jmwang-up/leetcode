class Solution:
    def longestValidParentheses(self, s: str) -> int:


        n = len(s)
        if n <= 1:
            return 0

        dp = [0] * (n + 1)

        for i in range(1, n):
            if s[i] == ')' and s[i - 1] == '(':
                if i > 2:
                    dp[i] = dp[i - 1] + 2
                else:
                    dp[i] = 2
            elif s[i] == ')' and s[i - 1] == ')':
                # 假设i - 1 结尾的是有效括号字符串
                # 所以dp[i]等于dp[i - 1] + 2(前提是i - dp[i - 1] - 1的值是'('), 在加上dp[i]之前的有效括号长度, dp[i - dp[i - 1 - 2]
                if i - dp[i - 1] - 1 > 0 and s[i - dp[i - 1] - 1] == '(':
                    dp[i] = dp[i - 1] + 2 + dp[i - dp[i - 1] - 1]
        return max(dp)
