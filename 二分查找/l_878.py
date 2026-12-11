from math import lcm

class Solution:
    def nthMagicalNumber(self, n: int, a: int, b: int) -> int:

        left = min(a, b)
        lcm_val = lcm(a, b)
        right = min(a, b) * n

        MOD = 10**9 + 7

        while left < right:

            mid = (right + left) // 2
            # 缩小上界
            if mid // a + mid // b - mid // lcm_val >= n:
                right = mid 
            else:
                left = mid + 1
            # print(left, right)
        return right % MOD


if __name__ == "__main__":

    so = Solution()

    print(so.nthMagicalNumber(4, 2, 3))
    print(so.nthMagicalNumber(1, 2, 3))