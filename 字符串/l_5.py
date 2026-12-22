class Solution:
    def longestPalindrome(self, s: str) -> str:

        # 中心扩展法, 假设i字符或者i和i+1字符为回文字符的最中间字符
        

        n = len(s)
    
        def isPalindrome(s, l, r):

            while l > -1 and r < len(s) and s[l] == s[r]:
                l -= 1
                r += 1

            return s[l + 1, r]

        res = ""
        for i in range(n):

            s1 = isPalindrome(s, i, i)
            s2 = isPalindrome(s, i, i + 1)

            if len(s1) > len(res):
                res = s1
            if len(s2) > len(res):
                res = s2

        return s2


            



