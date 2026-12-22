
class Solution:
    def calculateScore(self, word: str, chars: str, limits: list[int]) -> int:

        # a在word中的前2次出现得1分, 如果大于2次就得0分
        # word中未出现在chars的也得0分
        from collections import defaultdict
        counts = defaultdict(int)
        indexs = { v:i for i, v in enumerate(chars)}
        # print(indexs)
        res = 0
        for w in word:
            if w not in indexs:
                continue
            counts[w] += 1
            in_chars_index = indexs[w]
            limit = limits[in_chars_index]
            if counts[w] > limit:
                continue
            res += 1
        return res


if __name__ == "__main__":

    so = Solution()
    print(so.calculateScore('aabbc', 'abc', [2, 1, 3]))
    print(so.calculateScore('aba', 'abc', [1,2,5]))
    print(so.calculateScore('leetcode', 'etc', [2,1,2]))