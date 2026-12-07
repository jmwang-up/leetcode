from collections import Counter,defaultdict
from typing import List

class Solution:
    def findItinerary(self, tickets: list[list[str]]) -> list[str]:

        # 构造图  计算出度和入度
        degs = Counter()
        graph = defaultdict(list)

        for x, y in tickets:
            # 构造图
            graph[x].append(y)
            # 维护出度
            degs[x] += 1
            # 维护入度
            degs[y] -= 1

        # 确认起点, 出度和入度的差值为1, 则为起点
        start = 'JUK'
        for node, deg in degs.items():
            if deg == 1:
                start = node
        res = []

        def dfs(x):

            while graph[x]:
                y = graph[x].pop()
                dfs(y)
                res.append([x, y])

        dfs(start)

        return res[::-1]
