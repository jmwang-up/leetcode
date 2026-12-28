from typing import List
import heapq

class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:

        n = len(nums)
        heap = []
        for i in range(n):
            heapq.heappush(heap, nums[i])

        for i in range(n):
            if i == n - k:
                return heapq.heappop(heap)
            heapq.heappop(heap)


if __name__ == '__main__':

    so = Solution()
    print(so.findKthLargest([3,2,1,5,6,4], 2))