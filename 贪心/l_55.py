class Solution:
    def canJump(self, nums: list[int]) -> bool:
        
        max_add = nums[0]
        n = len(nums)

        for i in range(1, n):

            if i <= max_add:
                max_add = max(max_add, i + nums[i])
        
        return max_add >= n - 1