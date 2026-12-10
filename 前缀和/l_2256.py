from typing import List

class Solution:
    def minimumAverageDifference(self, nums: List[int]) -> int:

        """
        前缀和[0, 2, 7, 10, 19, 24, 27]
        后缀和[0, 3, 8, 17, 20, 25, 27]
        """
        n = len(nums)
        prefix = [0] * (n + 1)
        post = [0] * (n + 1)

        for i in range(n):
            prefix[i + 1] = prefix[i] +  nums[i]

        for i in range(n):
            post[i + 1] = post[i] + nums[n - i - 1]

        diff_avgs = []
        # print(prefix, post)
        for i in range(n):
            before = prefix[i + 1]
            after = post[n - i - 1]
            if n - i - 1 == 0:
                after_diff = 0
            else:
                after_diff = after // (n - i - 1)
            cur_avg_diff = abs(before // (i + 1) - after_diff)
            diff_avgs.append([cur_avg_diff, i])
        diff_avgs.sort(key=lambda x:x[0])
        
        return diff_avgs[0][1]

if __name__ == "__main__":

    so = Solution()
    print(so.minimumAverageDifference([2,5,3,9,5,3]))
    print(so.minimumAverageDifference([4,2,0]))