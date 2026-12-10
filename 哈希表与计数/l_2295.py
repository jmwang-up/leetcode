class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        pos = {x: i for i, x in enumerate(nums)}
        # print(pos)
        """
        x index y
        1 0 nums[0] = y
        """
        for x, y in operations:
            index = pos[x]
            nums[index] = y
            pos.pop(x)
            pos[y] = index

        return nums 

if __name__ == '__main__':

    so = Solution()
    print(so.arrayChange([1,2,4,6], [[1,3],[4,7],[6,1]]))
    print(so.arrayChange([1,2], [[1,3],[2,1],[3,2]]))