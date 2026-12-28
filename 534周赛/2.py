class Solution:
    def findPermutationDifference(self, s: str, t: str) -> int:

        from collections import defaultdict

        s_dict = defaultdict(list)
        t_dict = defaultdict(list)

        for i, v in enumerate(s):
            s_dict[v].append(i)

        for i, v in enumerate(t):
            t_dict[v].append(i)

        res = 0
        # print(s_dict, t_dict)
        for c in set(s):
            # res += abs(sum(s_dict[c]) - sum(t_dict[c]))
            list_s = s_dict[c]
            list_t = t_dict[c]

            for i in range(len(list_s)):
                res += abs(list_s[i] - list_t[i])
        return res


if __name__ == "__main__":

    so = Solution()
    print(so.findPermutationDifference('aab', 'aba'))