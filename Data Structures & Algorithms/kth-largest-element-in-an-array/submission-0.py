import heapq
class Solution:
    def findKthLargest(self, nums: List[int], k: int) -> int:
        min_heap = list()
        for i, num in enumerate(nums):
            if i < k:
                heapq.heappush(min_heap, num) # Fill heap with k many elements
                continue
            if min_heap[0] < num:
                heapq.heappop(min_heap)
                heapq.heappush(min_heap, num)
        return min_heap[0]
