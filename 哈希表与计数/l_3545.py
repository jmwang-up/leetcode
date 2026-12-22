from collections import Counter

class Solution:
    def minDeletion(self, s: str, k: int) -> int:
    
        counts = Counter(s)
        counts_list = sorted(counts.items(), key=lambda item:item[1])
        res = 0
        n = len(counts_list)
        for i in range(n - k):
            res += counts_list[i][1]

        return res

if __name__ == '__main__':

    so = Solution()
    so.minDeletion('aabc', 2)