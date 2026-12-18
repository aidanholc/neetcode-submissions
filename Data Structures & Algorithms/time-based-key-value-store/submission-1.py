class TimeMap:

    def __init__(self):
        self.internal_map = dict()
        
    def set(self, key: str, value: str, timestamp: int) -> None:
        # Constraint is that timestamps of set are strictly increasing, so logic doesn't need to be more complicated
        if key not in self.internal_map:
            self.internal_map[key] = [[], []]
        self.internal_map[key][0].append(timestamp)
        self.internal_map[key][1].append(value)

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.internal_map:
            return ""
        timestamp_list = self.internal_map[key][0]
        value_map = self.internal_map[key][1]
        
        l = 0
        r = len(timestamp_list)
        while l <= r:
            mid = l + ((r - l) // 2)
            if timestamp_list[mid] > timestamp:
                if r == mid:
                    return ""
                r = mid
            elif mid + 1 < len(timestamp_list) and timestamp_list[mid+1] <= timestamp:
                l = mid
            else:
                return value_map[mid]
