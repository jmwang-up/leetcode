import heapq

class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:

        from collections import Counter

        counts = Counter(nums)
        heap = []
        for num, count in counts.items():
            heapq.heappush(heap, (count, num))
            if len(heap) > k:
                heapq.heappop(heap)

        res = []
        for _ in range(k):
            res.insert(0, heapq.heappop())
        return res

if __name__ == '__main__':

    so = Solution()
    print(so.topKFrequent([1,1,1,2,2,3], 2))