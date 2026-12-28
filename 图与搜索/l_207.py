from collections import deque

class Solution:
    def canFinish(self, numCourses: int, prerequisites: list[list[int]]) -> bool:

        graph = [ [] for _ in range(numCourses)]

        # 入度, 进去该节点的拓扑
        indegree = [0] * numCourses

        for a,b in prerequisites:
            # 学习a依赖b
            graph[b].append(a)
            indegree[a] += 1

        quene = deque()

        # 把入度为0的写入队列，后面进行bfs遍历
        # 0 1 2 -> [[1, 2] ]

        for indeg in indegree:
            if indeg == 0:
                quene.append(indeg)

        count = 0
        while quene:
            for _ in range(len(quene)):
                # 要学习的课程
                course_num = quene.popleft()
                count += 1
                for c in graph[course_num]:
                    quene.append(c)
                    # 入读减一, 直到0, 说明没有依赖的课程了
                    indegree[c] -= 1
        return count == numCourses
        