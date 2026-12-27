class Point:
    def __init__(self, x, y):
        self.x = x
        self.y = y
class Solution:
    def minCostConnectPoints(self, points: List[List[int]]) -> int:

        n = len(points)
        visited = set()
        heap = [(0, 0)]                     # (cost to connect, point index)
        total = 0

        while len(visited) < n:
            cost, i = heapq.heappop(heap)   # the cheapest connection available
            if i in visited:
                continue                     # already connected
            visited.add(i)
            total += cost

            for j in range(n):              # offer connections to every other point
                if j not in visited:
                    d = abs(points[i][0] - points[j][0]) + abs(points[i][1] - points[j][1])
                    heapq.heappush(heap, (d, j))

        return total






        # def getDistance(list1, list2):
        #     point1.x- point2.x
        