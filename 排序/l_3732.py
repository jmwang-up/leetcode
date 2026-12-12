from typing import List

class Solution:
    def maxProduct(self, nums: List[int]) -> int:

        n = len(nums)
        res = []
        for i in range(n):
            nums[i] = abs(nums[i])
        nums.sort()


        return max(nums[-1] * nums[-2] * 10 ** 5)

if __name__ == "__main__":

    so = Solution()
    print(so.maxProduct([-4,-2,-1,-3]))
    print(so.maxProduct([-5, 7, 0]))