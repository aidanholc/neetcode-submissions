class Solution:
    def insert(self, intervals: List[List[int]], newInterval: List[int]) -> List[List[int]]:
        
        # Find where to place new interval
        l, r = 0, len(intervals) - 1
        while l <= r:
            mid = l + ((r - l) // 2)
            if intervals[mid][0] < newInterval[0]:
                l = mid + 1
            else:
                r = mid - 1

        intervals.insert(l, newInterval)


        merged_intervals = [intervals[0]]
        for interval in intervals[1:]:
            if merged_intervals[-1][1] < interval[0]:
                merged_intervals.append(interval)
            else:
                merged_intervals[-1][1] = max(merged_intervals[-1][1], interval[1])
        return merged_intervals