import heapq

class MedianFinder:

    def __init__(self):

        # 最小堆, 存左半部分
        self.small = []
        # 最大堆, 存右板部分
        self.large = []

    def addNum(self, num: int) -> None:

        if len(self.small) == len(self.large):
            # 往最小堆里面弹入num, 因为最小堆里面存的大数, 所以先写入在弹出最小到大顶堆, 最小堆作为数量多一的那个堆
            heapq.heappush(self.large, -heapq.heappushpop(self.small, num))
        else:
            heapq.heappush(self.small, -heapq.heappushpop(self.large, num))

    def findMedian(self) -> float:

        if len(self.large) == len(self.small):
            # 4 5 6 ... -3 -2 -1
            return (self.small[0] - self.large[0]) / 2
        else:
            return self.small[0]
        


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()