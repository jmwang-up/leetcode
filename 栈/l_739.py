class Solution:
    def dailyTemperatures(self, temperatures: list[int]) -> list[int]:
        # 单调栈

        n = len(temperatures)
        stack = []
        right = [0] * n
        for i in range(n - 1, -1, -1):
            # 下一个更大的
            while stack and temperatures[stack[-1]] <= temperatures[i]:
                stack.pop()

            if not stack:
                right[i] = 0
            else:
                right[i] = i


            stack.append(i)
        return right