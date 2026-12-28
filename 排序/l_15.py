class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:

        i = 0
        n = len(nums)
        res = []
        while i < n - 2:

            target = nums[i]
            two_nums = self.twoSum(nums[i+1:], 0 - target)
            for two_n in two_nums:
                res.append(two_n.append(target))
            while i < n - 2 and nums[i] == nums[i + 1]:
                i += 1

        return res


    def twoSum(self, nums, target):

        n = len(nums)
        l, r = 0, n - 1

        res = []
        while l < r:

            val = nums[l] + nums[r]
            if val < target:
                l += 1
            elif val > target:
                r -= 1
            else:
                res.append([nums[l], nums[r]])
                l += 1
                r -= 1
                # 去重
                while l < n - 1 and nums[l] == nums[l - 1]:
                    l += 1

                while r > 0 and nums[r] == nums[r + 1]:
                    r -= 1

        return res