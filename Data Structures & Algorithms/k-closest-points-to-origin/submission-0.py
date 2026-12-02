import heapq

class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        distances = [(coord[0] ** 2 + coord[1] ** 2) ** .5 for coord in points]
        distance_to_points = [
            {"point": point, "distance": distance} for point, distance in zip(points, distances)
        ]
        smallest_points = heapq.nsmallest(k, distance_to_points, key = lambda x: x['distance'])
        return [x['point'] for x in smallest_points]