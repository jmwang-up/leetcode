class Solution:
    def longestPalindrome(self, s: str) -> str:
        
        #i j i是开头的索引，j是结束的索引
        # 如果j - i = 0, 说明长度为1, 则是回文子串
        # 如果j - i = 1, 说明长度为2，如果s[i] == s[j], 则为回文子串
        # 如果j - i > 2, 说明长度大于2, 则i 到 j的子串需要满足s[i] == s[j] 以及dp[i + 1][j - 1], 才能说明是回文子串
        # 状态应该是i到j范围的子串是否是回文子串
        # 选择应该是是否将i 和 j算入回文子串中
        n = len(s)
        dp = [[False] * n for _ in range(n)]
        max_len = 1
        res = s[0]
        for length in range(1, n + 1):
        # 0...n
        # 枚举所有长度的的子串
            for i in range(n - length + 1):
                # 0 1 2
                j = i + length - 1
                if i == j:
                    dp[i][j] = True
                # 长度为2
                elif j - i == 1: 
                    if s[i] == s[j]:
                        dp[i][j] = True
                    else:
                        dp[i][j] = False
                else: 
                    dp[i][j] = dp[i + 1][j - 1] and s[i] == s[j]


                if dp[i][j] and length >= max_len:
                    res = s[i:j+1]
                    max_len = length
        print(dp)
        return res


if __name__ == '__main__':

    so = Solution()
    print(so.longestPalindrome("cbbd"))
    # print(so.longestPalindrome("babad")) 