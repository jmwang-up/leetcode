from math import gcd

class Solution:
    def countSubarrays(self, nums: list[int]) -> int:

        # 0 1 0 -> 2
        # 1 1 0 -> 6
        # 按位与等于2
        # 0 1 1 -> 3

        # 如果按位于的结果和最大公约数不同的话，则移动滑动窗口

        def get_gcd(nums):

            res = nums[0]
            for i in range(1, len(nums)):
                res = gcd(res, nums[i])
            return res

        def get_y_num(nums):

            res = nums[0]
            for i in range(1, len(nums)):
                res = res & nums[i]
            return res


        l, r = 0, 0
        n = len(nums)
        res = 0
        while r < n:

            gcd_num = get_gcd(nums[l:r + 1])
            other_num = get_y_num(nums[l:r + 1])

            r += 1

            if gcd_num == other_num:
                res += 1
                continue

            l += 1

        return res


if __name__ == '__main__':

    so = Solution()
    print(so.countSubarrays([2,6,3]))
 

