class Solution:
    def findFarmland(self, land: list[list[int]]) -> list[list[int]]:

        # 先找左上角
        m = len(land)
        n = len(land[0])
        res = []
        for i in range(m):
            for j in range(n):
                if land[i][j] == 0 or (i - 1 >= 0 and land[i - 1][j] != 0) or (j - 1 >= 0 and land[i][j - 1] != 0):
                    continue
                r1 = i + 1
                while r1 < m and land[r1][j] == 1:
                    r1 += 1
                c1 = j + 1
                while c1 < n and land[i][c1] == 1:
                    c1 += 1
                res.append([i, j, r1 - 1,c1 - 1])
        return res