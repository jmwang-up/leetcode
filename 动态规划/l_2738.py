from typing import List

class Solution:
    def longestSubarray(self, nums: List[int]) -> int:
        
        n = len(nums)
        # 以i结尾的非递减子数组
        prev = [0] * n
        prev[0] = 1
        # 以i开头的非递减子数组
        suff = [0] * n
        suff[-1] = 1 


        for i in range(1, n):

            if nums[i - 1] <= nums[i]:
                prev[i] = prev[i - 1] + 1
            else:
                prev[i] = 1

        for i in range(n - 1, 0, -1):

            if nums[i - 1] <= nums[i]:
                suff[i - 1] = suff[i] + 1
            else:
                suff[i - 1] = 1

        print(f"prev:{prev}, suff:{suff}")
        res = max(max(prev), max(suff)) + 1
        for i in range(1, n - 1):
            if nums[i - 1] <= nums[i + 1]:
                res = max(res, prev[i - 1] + suff[i + 1] + 1)

        return res
            
            

 


if __name__ == "__main__":

    so = Solution()
    so.longestSubarray([1,2,6,3,5])
    so.longestSubarray([2,2,2,2,2])
