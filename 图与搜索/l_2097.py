from typing import List
from collections import defaultdict, Counter

class Solution:
    def validArrangement(self, pairs: List[List[int]]) -> List[List[int]]:

        # 构造图，算出度和入度
        graph = defaultdict(list)
        degs = Counter()
        # 构造图，算出度和入度
        for x, y in pairs:
            graph[x].append(y)
            # 出度+1
            degs[x] += 1
            # 入度-1, 如果出度-入度等于1, 就是起点
            degs[y] -= 1
        # 根据出度和入度的差, 确定起点
        start = pairs[0][0]
        for node, deg in degs.items():
            if deg == 1:
                start = node
        # 再根据# 3. Hierholzer 算法确定顺序
        res = []

        def dfs(x):
            while graph[x]:
                y = graph[x].pop()
                dfs(y)
                res.append([x, y])

        dfs(start)
        return res[::-1]
    