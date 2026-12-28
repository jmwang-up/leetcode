class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:


        res = 0
        cur_len = 0

        num_set = set(nums)
        # print(data)
        for num in num_set:
            if num - 1 not in num_set:
                cur_len = 1
                while True:
                    if num + 1 in num_set:
                        cur_len += 1
                        num += 1
                        continue
                    break
                res = max(res, cur_len)
        return res


if __name__ == "__main__":

    so = Solution()
    so.longestConsecutive([100,4,200,1,3,2])