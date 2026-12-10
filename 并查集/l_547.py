from typing import List

class UnionFind:

    def __init__(self, n):

        # 初始化并查集 数组下标是子节点 数组元素是父节点
        self.parent = list(range(n))
        # 每个子集的大小
        self.size = [1] * n
        # 集合个数
        self.count = n

    def find(self, x):
        # 查
        if self.parent[x] != x:
            #  self.parent[x] 表示x的父节点
            #  self.find(self.parent[x]) 表示x的
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]

    def union(self, x, y):
        # 并

        root_x = self.find(x)
        root_y = self.find(y)

        # 根节点一样 不用合并
        if root_x == root_y:
            return False

        # 按照子集大小合并, x这个子集小, 那就把x和合并到y
        if self.size[root_x] < self.size[root_x]:
            root_x, root_y = root_y, root_x

        #y的父节点
        self.parent[root_y] = root_x
        self.size[root_x] += self.size[root_y]

        self.count -= 1
        return True

    def is_connected(self, x, y):

        return self.find(x) == self.find(y)



class Solution:
    def findCircleNum(self, isConnected: List[List[int]]) -> int:


        rows = len(isConnected)
        colums = len(isConnected[0])

        n = rows * colums
        uf = UnionFind(n)

        for i in range(rows):
            for j in range(colums):
                if isConnected[i][j] == 1:
                    uf.union(i, j)

        print(uf.parent)
        return 1

    