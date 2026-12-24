class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        if k == len(points):
            return points
        if k == 0:
            return []
        
        distances = []
        for point in points:
            x, y = point
            distance = math.sqrt(x**2 + y**2)
            distances.append((distance, point))
        heapq.heapify(distances)
        res = []
        for i in range(k):
            res.append(heapq.heappop(distances)[1])
        return res

