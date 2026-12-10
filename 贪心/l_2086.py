class Solution:
    def minimumBuckets(self, hamsters: str) -> int:
        

        # 如果两侧都没有食物桶,优先放右边
        # 如果右侧无法放置食物桶, 那就往左边放，左边放不成，那就说明无法喂养， 返回-1

        n = len(hamsters)
        new_hamsters = [c for c in hamsters]
        # print(new_hamsters)
        res = 0

        i = 0 
        while i < n:
            # print(i)
            state = new_hamsters[i]
            if i - 1 >= 0 and new_hamsters[i - 1] == '1':
                i = i + 1
                continue
            # i位置是老鼠, 
            if state == 'H':
                # 检查右边能放不
                if i + 1 < n and new_hamsters[i + 1] == '.':
                    new_hamsters[i + 1] = '1'
                    res += 1
                    i = i + 2
                else:
                    # 右边不能放
                    if i - 1 >= 0 and new_hamsters[i - 1] == '.':
                        new_hamsters[i - 1] = '1'
                        res += 1
                        i = i + 1
                    else:
                        return -1
            else:
                i = i + 1
        return res


if __name__ == "__main__":

    so = Solution()
    print(so.minimumBuckets("H..H"))
    print(so.minimumBuckets("H.H"))
    print(so.minimumBuckets(".H.H."))
    print(so.minimumBuckets(".HHH."))