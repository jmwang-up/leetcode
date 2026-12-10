from collections import defaultdict

class Solution:
    def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:

        s_length = len(s)
        sub_length = len(sub)

        mapping = defaultdict(set)
        for p in mappings:
            mapping[p[0]].add(p[1])
        
        for i in range(s_length):
            old_sub = [c for c in s[i:i + s_length]]
            new_sub = [c for c in sub]
            for i in range(sub_length):
                if new_sub[i] != old_sub[i] and  new_sub[i] not in mapping[old_sub[i]]:
                        break
                if i == sub_length -1:
                     return True
        return False
            

if __name__ == "__main__":

    so = Solution()
    s="9314o85hn6gc0amwqxipx4lgqokxlobgbhkcp6oyamuols1f2w65il0mm4i28omxq2occg7trfm6sx7o5zkoq4po5uzmuet"

    sub = "kcp6oyamuols1f2w65il0mm4i28omx"
    mappings = [["a","4"]]
    print(so.matchReplacement(s, sub, mappings))