class Solution:
    def extremumRatioSum(self, nums: list[int]) -> float:

        n = len(nums)
        res = 0
        for i in range(n):
            for j in range(i + 1, n + 1):
                print(i, j)
                mx = max(nums[i:j])
                mi = min(nums[i:j])
                # print(mx / mi)
                res += mx / mi

        return res


if __name__ == "__main__":

    so = Solution()
    print(so.extremumRatioSum([1,3,2]))
    # print(so.extremumRatioSum([3,7]))
    # print(so.extremumRatioSum([6,6,6,6,6]))