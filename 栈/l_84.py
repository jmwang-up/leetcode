class Solution:
    def largestRectangleArea(self, heights: list[int]) -> int:

        stack = []
        n = len(heights)

        left = [-1] * n
        # 上一个更小元素(下标)
        for i in range(n):
            while stack and heights[stack[-1]] >= heights[i]:
                stack.pop()
            if stack:
                left[i] = stack[-1]
            stack.append(i)

        right = [n] * n
        stack = []
        for i in range(n - 1, -1, -1):
            while stack and heights[stack[-1]] >= heights[i]:
                stack.pop()
            if stack:
                right[i] = stack[-1]
            stack.append(i)

        # print(f"left:{left}, right:{right}")
        res = heights[0]
        for i in range(n):
            height = heights[i]
            width = right[i] - left[i] - 1
            res = max(res, height * width)

        return res


if __name__ == '__main__':

    so = Solution()
    print(so.largestRectangleArea([2,1,5,6,2,3]))
        