"""
Definition of Interval:
class Interval(object):
    def __init__(self, start, end):
        self.start = start
        self.end = end
"""
import heapq
class Solution:
    def minMeetingRooms(self, intervals: List[Interval]) -> int:                
        intervals = sorted(intervals, key = lambda x: x.start)
        if len(intervals) == 0:
            return 0

        # Heap
        rooms = [intervals[0].end]
        for interval in intervals[1:]:
            if interval.start >= rooms[0]:
                heapq.heappop(rooms)
            heapq.heappush(rooms, interval.end)
        return len(rooms)
                
