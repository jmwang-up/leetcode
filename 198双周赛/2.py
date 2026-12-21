from collections import Counter

class Solution:
    def countSubarrays(self, nums: list[int]) -> int:

        l,r = 0, 0
        n = len(nums)
        res = 0
        count = Counter()
        while r < n:

            count[nums[r]] += 1 
            r += 1

            if r - l + 1 < 2:
                continue
    
            if count[nums[r - 1]] == 2 and nums[l] == nums[r - 1]:
                res += 1
                count[nums[l]] -= 1 
            l += 1
                

        return res


if __name__ == '__main__':

    so = Solution()
    print(so.countSubarrays([1,2,1,2,1]))
    print(so.countSubarrays([2,2,2]))
    print(so.countSubarrays([1,2,3]))
    print(so.countSubarrays([100,45,45,94]))

            
            

            