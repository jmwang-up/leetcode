class UnionFind:

    def __init__(self, n):

        self.parent = list(range(n))
        """
        [0 0 0 0 1 2]
        """
        self.size = [1] * n
        self.count = n

    def find(self, x):
        """
        查找x对应的根节点
        """
        # while x != self.parent[x]:
        #     x = self.parent[x]
        # return x

        # if x == self.parent[x]:
        #     return x

        # return self.find(self.parent[x])

        if x != self.parent[x]:
            # x的父节点       x的根节点
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]


    def union(self, x, y):
        """
        分别查找x和y的根节点
        """
        root_x = self.find(x)
        root_y = self.find(y)
        if root_y == root_x:
            
            self.parent[root_y] = root_x