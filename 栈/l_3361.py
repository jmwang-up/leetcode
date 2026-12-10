class Solution:
    def resultingString(self, s: str) -> str:

        stack = []

        for c in s:
            if stack and abs(ord(c) - ord('a')) in (1, 25):
                stack.pop()
            else:
                stack.append(c)
        return ''.join(stack)