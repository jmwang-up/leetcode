class Solution:
    def partitionLabels(self, s: str) -> list[int]:

        # 先记录每个字符的开始和结束位置，记为start, end
        # 贪心的第一个字符结束位置切割，假设a从开始到结束的位子之间的字母结束位置在start到end之间，可以，如果不在，按照之间的字母最晚的end切割
        
        ends = {}
        n = len(s)
        for i in range(n):
            ends[s[i]] = i

        end = 0
        max_end = 0
        res = []
        for i in range(n):

            max_end = max(max_end, ends.get(s[i], 0))
            
            if i == end:

                res.append(max_end - end + 1)
                end = max_end + 1
    
        return res