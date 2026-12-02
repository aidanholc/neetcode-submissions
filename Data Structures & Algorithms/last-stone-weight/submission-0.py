import heapq

class Solution:
    def lastStoneWeight(self, stones: List[int]) -> int:
        heapq.heapify_max(stones)
        while len(stones) > 1:
            x = heapq.heappop_max(stones) # Always heaviest
            y = heapq.heappop_max(stones) # Either lighter or tied
            if y < x: # If lighter
                x = x - y
                heapq.heappush_max(stones, x)
        if len(stones) == 0:
            return 0
        return stones[0]
