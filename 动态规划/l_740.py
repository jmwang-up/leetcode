class Solution:
    def deleteAndEarn(self, nums: list[int]) -> int:
        
        new_nums = [0] * (max(nums) + 1)

        for num in nums:
            new_nums[num] += num

        @cache
        def dfs(i):
            
            if i == 0:
                return new_nums[0]
            
            if i == 1:
                return max(new_nums[0], new_nums[1])

            return max(dfs(i - 1), dfs(i - 2) + new_nums[i])
        
        return dfs(max(nums))