class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        
        # from collections import Counter,defaultdict
        data = {}

        for ch in strs:
            ch_l = [c for c in ch]
            ch_l.sort()
            data[ch] = ''.join(ch_l)
        from collections import defaultdict
        res = defaultdict(list)

        for k, v in data.items():
            res[v].append(k)

        return list(res.values())


if __name__ == "__main__":

    so = Solution()
    so.groupAnagrams( ["eat", "tea", "tan", "ate", "nat", "bat"])
