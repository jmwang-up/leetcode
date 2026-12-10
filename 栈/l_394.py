class Solution:
    def decodeString(self, s: str) -> str:
        """
        "3[a]2[bc]"
        dight_stack 3 2
        字母栈 a bc

        "3[a2[c]]"

        数字栈
        3 
        [ a 2 
        """