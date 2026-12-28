class Solution:
    def maxArea(self, height: list[int]) -> int:
        
        # l r
        # min(height[l], height[r]) * (r - l)
        n = len(height)
        l, r = 0, n - 1
        res = 0
        while l < r:
            cur_area = min(height[l], height[r]) * (r - l)
            res = max(res, cur_area)

            if height[l] < height[r]:
                l += 1
            else:
                r -= 1
        return res