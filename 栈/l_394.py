class Solution:
    def decodeString(self, s: str) -> str:
        
        output = []
        oper = []
        
        
        for c in s:
            if (not oper or oper[-1] == ']') and 'a' <= c <= 'z':
                output.append(c)
            elif oper[-1] == '[' and 'a' <= c <= 'z':
                oper.append(c)
            elif c == '[':
                # 怎么处理
                # 写入oper
                oper.append(c)
            elif c == ']':
                s = ''
                while oper and oper[-1] != '[':
                    s += oper.pop()
                # 弹出[
                oper.pop()
                # 弹出数字
                num = oper.pop()
                oper.append(int(num) * s)
            elif c.isdigit():
                # 写入oper
                oper.append(c)

        for c in oper:
            output.append(c)
        print(output)
        return ''.join(output)