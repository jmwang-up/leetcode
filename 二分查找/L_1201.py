from math import lcm


class Solution:
    def nthUglyNumber(self, n: int, a: int, b: int, c: int) -> int:
        
        left = min(a,b,c)
        right = min(a, b, c) * n

        lcm_ab = lcm(a, b)
        lcm_bc = lcm(b, c)
        lcm_ac = lcm(a, c)

        lcm_abc = lcm(lcm_ab, c)

        while left < right:

            mid = (right + left) // 2

            cnt = mid // a + mid // b + mid // c - mid // lcm_ab - mid // lcm_bc - mid // lcm_ac + mid // lcm_abc

            if cnt >= n:
                right = mid
            else:
                left = mid + 1

        return right 


if __name__ == "__main__":

    so = Solution()
    print(so.nthUglyNumber(3, 2, 3, 5))